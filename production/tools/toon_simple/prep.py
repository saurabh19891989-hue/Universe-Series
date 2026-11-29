#!/usr/bin/env python3
"""Prepare the SIMPLE-style rig pictures (run once after the pictures are made).
For each character: key the blank base off green, then for every gesture drawing:
  1. register it to the blank base (ORB + RANSAC similarity on the head and shoulders, refined with ECC),
  2. keep the base pixels wherever the drawing did not really change (kills boil in the torso),
  3. force the head region (hair, face, ears, neck) to the base head, so the head is ONE fixed drawing.
Writes SCRATCH/simple/rig/<char>_<pose>.png (RGBA, 2x, cropped to the character box) and rig/boxes.json.
usage: prep.py [char ...]"""
import os, sys, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import S, P, RIG, K, RIGS, load_rigs
os.makedirs(RIG, exist_ok=True)

def key_green(bgr):
    f = bgr.astype(np.float32) / 255; b, g, r = f[..., 0], f[..., 1], f[..., 2]
    d = g - np.maximum(r, b)
    a = np.clip(1 - (d - 0.10) / 0.22, 0, 1)
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    g2 = np.minimum(g, np.maximum(r, b) + 0.04)               # despill
    rgb = np.dstack([r, np.where(a < 0.999, g2, g), b])
    return np.dstack([rgb, a])

def register(src, dst, mask):
    """similarity transform mapping src -> dst, estimated on mask (in dst coords)"""
    g1 = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY); g2 = cv2.cvtColor(dst, cv2.COLOR_BGR2GRAY)
    orb = cv2.ORB_create(4000)
    k1, d1 = orb.detectAndCompute(g1, None); k2, d2 = orb.detectAndCompute(g2, mask)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d1, d2)
    p1 = np.float32([k1[x.queryIdx].pt for x in m]); p2 = np.float32([k2[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.5, maxIters=5000)
    W = np.vstack([M, [0, 0, 1]]).astype(np.float32)
    try:   # ECC refinement (affine) on the head region
        warp = M.astype(np.float32)
        _, warp = cv2.findTransformECC(g2.astype(np.float32), g1.astype(np.float32), cv2.invertAffineTransform(warp).astype(np.float32),
                                       cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mask, 5)
        M2 = cv2.invertAffineTransform(warp)
        if np.abs(M2 - M).max() < 6: M = M2
    except cv2.error:
        pass
    return M, int(inl.sum())

def head_mask(c, shape):
    r = RIGS[c]; h, w = shape
    m = np.zeros((h, w), np.float32)
    cv2.fillPoly(m, [np.array(r["head_poly"], np.int32)], 1.0)
    return m

def bubble_glass(out, base, hm, base_bgr):
    """the Baron's helmet: the see-through inside of the bubble gets a faint pale-blue glass tint"""
    f = base_bgr.astype(np.int16); green = (f[..., 1] - np.maximum(f[..., 0], f[..., 2])) > 60   # green, also the darker glass green
    clear = (green & (hm > 0)).astype(np.uint8)
    cx, cy, rr = RIGS["baron"]["bubble"]                    # the bubble as drawn: a circle (read from the picture)
    circ = np.zeros_like(clear); cv2.circle(circ, (cx, cy), rr - 5, 1, -1)
    inside = clear * circ
    yy, xx = np.mgrid[0:clear.shape[0], 0:clear.shape[1]].astype(np.float32)
    rn = np.clip(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / rr, 0, 1)
    m = (inside * (0.03 + 0.22 * rn ** 6)).astype(np.float32)[..., None]     # clear in the middle, a glassy rim
    o = out.copy(); o[..., :3] = np.where(inside[..., None] > 0, np.float32([0.86, 0.94, 1.0]), o[..., :3])
    o[..., 3:] = np.where(inside[..., None] > 0, m, o[..., 3:]); return o

def build(c):
    r = RIGS[c]
    base_bgr = cv2.imread(f"{P}/{c}_blank.png")
    base = key_green(base_bgr)
    hm = head_mask(c, base.shape[:2])
    x0, y0, x1, y1 = r["box"]
    poses = ["blank"] + r["poses"]
    info = {}
    reg_mask = (cv2.dilate(hm, np.ones((41, 41), np.uint8)) > 0).astype(np.uint8) * 255
    for p in poses:
        if p == "blank":
            out = base.copy(); M = np.float32([[1, 0, 0], [0, 1, 0]]); n = -1
        else:
            src = cv2.imread(f"{P}/{c}_{p}.png")
            M, n = register(src, base_bgr, reg_mask)
            wsrc = cv2.warpAffine(src, M, (base.shape[1], base.shape[0]), flags=cv2.INTER_CUBIC, borderValue=(0, 255, 0))
            pk = key_green(wsrc)
            # unchanged areas -> base pixels (no boil); changed areas (arms, hands, props) -> the drawing
            diff = np.abs(pk[..., :3] * pk[..., 3:] - base[..., :3] * base[..., 3:]).max(2)
            ch = ((diff > 0.18) | (np.abs(pk[..., 3] - base[..., 3]) > 0.3)).astype(np.uint8)
            ch = cv2.morphologyEx(ch, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
            ch = cv2.morphologyEx(ch, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            nlab, lab, st, _ = cv2.connectedComponentsWithStats(ch, 8)
            keep = np.isin(lab, [i for i in range(1, nlab) if st[i, 4] > 150]).astype(np.uint8)
            keep = cv2.dilate(keep, np.ones((15, 15), np.uint8))
            keep = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 2.0)
            keep = np.minimum(keep, 1 - hm)            # the head is always the base head
            out = base * (1 - keep[..., None]) + pk * keep[..., None]
        if c == "baron": out = bubble_glass(out, base, hm, base_bgr)
        crop = out[y0:y1, x0:x1]
        big = cv2.resize(crop, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
        big = np.clip(big, 0, 1)
        # crisp the upscaled flat art a little
        bl = cv2.GaussianBlur(big[..., :3], (0, 0), 1.2); big[..., :3] = np.clip(big[..., :3] * 1.35 - bl * 0.35, 0, 1)
        cv2.imwrite(f"{RIG}/{c}_{p}.png", cv2.cvtColor((big * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
        info[p] = dict(M=np.asarray(M).tolist(), inliers=n)
        print(c, p, "inliers", n, "M", np.round(np.asarray(M), 3).tolist(), flush=True)
    json.dump(info, open(f"{RIG}/{c}_reg.json", "w"), indent=1)

def tap_lift(c="mira", touch="g5b", under="g3b", out="g5t", pivot=(1080, 1560), ang=1.6):
    """a code-made in-between for the tap: the tapping arm of `touch` (its own drawing, cut by the difference to `under`,
    where the arm is down) rotated a little about the elbow, lifting the fingertip off the form; the vacated area
    shows `under` (same form, same costume). Canvas (2x) coordinates."""
    rd = lambda n: cv2.cvtColor(cv2.imread(f"{RIG}/{c}_{n}.png", cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    a, b = rd(touch), rd(under)
    d = (np.abs(a - b).max(2) > 0.2).astype(np.uint8); d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8); i = np.argmax(st[1:, 4]) + 1
    m = cv2.dilate((lab == i).astype(np.uint8), np.ones((7, 7), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    R = cv2.getRotationMatrix2D(pivot, ang, 1.0)
    arm = cv2.warpAffine(a * m, R, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR)
    am = cv2.warpAffine(m, R, (a.shape[1], a.shape[0]))[..., None]
    o = a * (1 - m) + b * m                                   # arm removed: what is under it
    o = o * (1 - am) + arm                                    # the lifted arm on top (premultiplied by its mask)
    cv2.imwrite(f"{RIG}/{c}_{out}.png", cv2.cvtColor((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    print("derived", c, out)

if __name__ == "__main__":
    for c in (sys.argv[1:] or list(RIGS)): build(c)
    if not sys.argv[1:] or "mira" in sys.argv[1:]: tap_lift()
