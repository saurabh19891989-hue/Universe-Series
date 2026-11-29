#!/usr/bin/env python3
"""One-sheet feature sets (sample 6, stage A2).
A mouth chart (3x3) and an eye chart (3x4) are generated as ONE picture each, so lips, teeth, lashes and
liner match in every cell. This module cuts the cells, registers each cell to the character's base close-up
(SIFT + RANSAC similarity), colour-matches it on a ring round the feature and feathers it well outside the
lips/lids, giving per-shape RGBA overlays in BASE picture coordinates. Gesture poses (edits of the base) get
a base->pose affine (ECC on the head) so the same overlays land on them.
usage: s6_face.py BUILD   (writes SCRATCH/s5/s6f/<char>_<kind>_<i>.png overlays + reg.json)"""
import json, os, sys, numpy as np, cv2
S = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
CX = f"{S}/cx/s5"; OUT = f"{S}/s5/s6f"
LM = json.load(open(f"{S}/s5/lm_all.json"))
BASE = {"J": "J5_cu", "M": "M5_cu", "B": "BS_cu"}
MOUTH = ["A", "B", "C", "D", "E", "F", "G", "H", "X"]          # chart order -> Rhubarb shape
EYES2 = ["hleft", "hright", "hdown", "hup", "L34", "Lhalf", "Lnear", "Dhalf", "R34", "Rhalf", "wider", "wider_h"]
EYES = ["open", "e34", "half", "near", "closed", "left", "right", "down", "up", "wide", "squint", "sceptic"]

def green(im):
    f = im.astype(np.float32); return (f[..., 1] - np.maximum(f[..., 0], f[..., 2])) > 40
def cells(path, rows, cols):
    im = cv2.imread(path); h, w = im.shape[:2]
    fg = (~green(im)).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(fg, np.ones((5, 5), np.uint8)), 8)
    big = sorted(range(1, k), key=lambda i: -st[i, 4])[:rows * cols]
    ok = len(big) == rows * cols and min(st[i, 4] for i in big) > 0.3 * max(st[i, 4] for i in big)
    if ok:
        ys = sorted(big, key=lambda i: st[i, 1] + st[i, 3] / 2)
        out = []
        for r in range(rows):
            row = sorted(ys[r * cols:(r + 1) * cols], key=lambda i: st[i, 0])
            for i in row:
                x, y, ww, hh = st[i, :4]; out.append(im[y:y + hh, x:x + ww].copy())
        return out, "components"
    # fallback: equal grid over the content box
    ys, xs = np.nonzero(fg); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cw, ch = (x1 - x0) / cols, (y1 - y0) / rows
    return [im[int(y0 + r * ch):int(y0 + (r + 1) * ch), int(x0 + c * cw):int(x0 + (c + 1) * cw)].copy() for r in range(rows) for c in range(cols)], "grid"

SIFT = cv2.SIFT_create(4000)
def register(cell, base, roi, exclude=None):
    """similarity cell->base (base coords), using features of the base inside roi"""
    x0, y0, x1, y1 = roi
    b = cv2.cvtColor(base[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY); c = cv2.cvtColor(cell, cv2.COLOR_BGR2GRAY)
    cm = (~green(cell)).astype(np.uint8) * 255
    if exclude is not None:
        ex = np.zeros_like(cm);
    kb, db = SIFT.detectAndCompute(b, None); kc, dc = SIFT.detectAndCompute(c, cm)
    if db is None or dc is None: return None, 0
    m = cv2.BFMatcher().knnMatch(dc, db, k=2)
    good = [a for a, bb in (p for p in m if len(p) == 2) if a.distance < 0.78 * bb.distance]
    if len(good) < 8: return None, len(good)
    src = np.float32([kc[g.queryIdx].pt for g in good]); dst = np.float32([kb[g.trainIdx].pt for g in good]) + [x0, y0]
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=4.0, maxIters=5000)
    return M, int(inl.sum()) if inl is not None else 0

MOUTH_TOP = {}      # per character: hard top edge of the mouth patch (keeps the base moustache/nose)
def feature_mask(l, kind, shape, who=None):
    m = np.zeros(shape[:2], np.float32)
    if kind == "mouth" and who in ("J", "B"):
        (cx, cy), w = l["mouth_c"], l["mouth_w"]
        (lx, ly), (rx, ry) = l["mouth_l"], l["mouth_r"]
        top = l["lip_top"][1] - (3 if who == "J" else 0) if who == "J" else 462
        bot = l["chin"][1] + 0.05 * w
        half = 0.62 * w if who == "J" else 0.40 * w
        poly = np.array([[cx - half, top + (ly - cy) * 0.6], [cx + half, top + (ry - cy) * 0.6], [cx + half * 0.8, bot], [cx - half * 0.8, bot]], np.int32)
        cv2.fillPoly(m, [poly], 1.0)
        oval = np.zeros_like(m); cv2.fillPoly(oval, [np.array(l["oval"], np.int32)], 1.0)
        oval = cv2.erode(oval, np.ones((int(0.22 * w) | 1, int(0.22 * w) | 1), np.uint8))   # stay inside the cheek contour
        m = m * oval
        # soft at the sides and bottom, hard (2 px) along the top edge under the moustache
        soft = cv2.GaussianBlur(m, (0, 0), max(4, w * 0.07))
        hard = cv2.GaussianBlur(m, (0, 0), 1.2)
        yy = np.arange(m.shape[0])[:, None].astype(np.float32)
        k = np.clip((yy - top) / max(6, w * 0.12), 0, 1)
        m = np.minimum(hard, soft * k + hard * (1 - k))
        return m, max(4, w * 0.07)
    if kind == "mouth":
        (cx, cy), w = l["mouth_c"], l["mouth_w"]
        top = min(l["lip_top"][1], cy) - 0.38 * w; bot = l["chin"][1] - 0.02 * w
        cv2.ellipse(m, (int(cx), int((top + bot) / 2)), (int(w * 0.95), int((bot - top) / 2)), 0, 0, 360, 1.0, -1)
        sig = max(6, w * 0.10)
    else:
        for e, b in (("eye_l", "brow_l"), ("eye_r", "brow_r")):
            ex0, ey0, ex1, ey1 = l[e]; bx0, by0, bx1, by1 = l[b]
            x0, x1 = min(ex0, bx0), max(ex1, bx1); y0, y1 = by0, ey1
            pw = (x1 - x0) * 0.32; ph = (y1 - y0) * 0.45
            cv2.ellipse(m, (int((x0 + x1) / 2), int((y0 + y1) / 2)), (int((x1 - x0) / 2 + pw), int((y1 - y0) / 2 + ph)), 0, 0, 360, 1.0, -1)
        sig = max(4, (l["eye_l"][2] - l["eye_l"][0]) * 0.10)
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), sig)
    return np.clip(m * 3.0, 0, 1), sig            # hard core over lids and brows: no soft halo on line art

def lip_match(fixed, base, l, m):
    """shift the cell's lip colour to the base rest lips (Mira's widest shape came out darker)"""
    x0, y0, x1, y1 = [int(v) for v in l["lips_box"]]
    def lips(im, box_only):
        f = im.astype(np.float32); r, g, b = f[..., 2], f[..., 1], f[..., 0]
        sel = (r - g > 85) & (r - b > 40) & (g < 110)
        if box_only:
            z = np.zeros_like(sel); z[y0:y1, x0:x1] = sel[y0:y1, x0:x1]; return z
        return sel & (m > 0.3)
    bl = lips(base, True); cl = lips(fixed, False)
    if bl.sum() < 30 or cl.sum() < 30: return fixed
    d = base[bl].astype(np.float32).mean(0) - fixed[cl].mean(0)
    out = fixed.copy(); out[cl] = np.clip(out[cl] + d * 0.85, 0, 255)
    return out

def overlay(cell, M, base, l, kind, who=None):
    h, w = base.shape[:2]
    warped = cv2.warpAffine(cell, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    valid = cv2.warpAffine(np.ones(cell.shape[:2], np.float32), M, (w, h), flags=cv2.INTER_LINEAR)
    valid = cv2.erode((valid > 0.99).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    m, sig = feature_mask(l, kind, base.shape, who)
    if kind == "mouth" and who == "B":
        # the Baron's moustache always comes from the base picture: only what shows beneath it changes
        f = base.astype(np.float32); sat = f.max(2) - f.min(2)
        mous = ((f.min(2) > 150) & (sat < 70)).astype(np.uint8)
        mous = cv2.morphologyEx(mous, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        mous = cv2.GaussianBlur(cv2.dilate(mous, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
        m = m * (1 - mous)
    m = m * valid * (~green(warped)) * (~green(base))
    # colour: low-frequency offset measured on a ring just outside the feature
    ring = ((cv2.dilate((m > 0.05).astype(np.uint8), np.ones((int(sig * 3) | 1, int(sig * 3) | 1), np.uint8)) > 0) & (m < 0.05)
            & (valid > 0) & ~green(base) & ~green(warped))
    # only skin sets the colour offset (hair, lashes and outlines in the ring made dark smudges)
    core = (m > 0.5) & ~green(base)
    skin = np.median(base[core].reshape(-1, 3), 0) if core.any() else base.reshape(-1, 3).mean(0)
    near = lambda im: np.linalg.norm(im.astype(np.float32) - skin, axis=2) < 55
    ring = (ring & near(base) & near(warped)).astype(np.float32)[..., None]
    num = cv2.GaussianBlur((base.astype(np.float32) - warped.astype(np.float32)) * ring, (0, 0), sig * 3)
    den = cv2.GaussianBlur(ring[..., 0], (0, 0), sig * 3)[..., None] + 1e-4
    fixed = np.clip(warped.astype(np.float32) + num / den, 0, 255)
    if kind == "mouth": fixed = lip_match(fixed, base, l, m)
    rgba = np.dstack([fixed[..., ::-1] / 255 * m[..., None], m]).astype(np.float32)   # RGB premultiplied
    return rgba

def build():
    os.makedirs(OUT, exist_ok=True); reg = {}
    for k, bn in BASE.items():
        base = cv2.imread(f"{CX}/{bn}.png"); l = LM[bn]
        ox = [p[0] for p in l["oval"]]; oy = [p[1] for p in l["oval"]]
        pad = 0.25 * (max(ox) - min(ox))
        roi = (int(max(0, min(ox) - pad)), int(max(0, min(oy) - pad)), int(min(base.shape[1], max(ox) + pad)), int(min(base.shape[0], max(oy) + pad)))
        for kind, rows, cols, names in (("mouth", 3, 3, MOUTH), ("eyes", 3, 4, EYES), ("eyes2", 3, 4, EYES2)):
            p = f"{CX}/FC_{kind}_{k}.png"
            if not os.path.exists(p): print("missing", p); continue
            cs, how = cells(p, rows, cols)
            Ms = []
            for i, c in enumerate(cs):
                M, n = register(c, base, roi); Ms.append((M, n))
            # robustness: one shared scale for the chart (cells are drawn at one size); per-cell translation+rotation
            scales = [np.hypot(M[0, 0], M[1, 0]) for M, n in Ms if M is not None and n >= 12]
            sc = float(np.median(scales)) if scales else None
            info = []
            for i, (c, (M, n)) in enumerate(zip(cs, Ms)):
                if M is None or n < 12 or sc is None:
                    info.append({"cell": names[i], "inliers": n, "ok": False}); continue
                s0 = np.hypot(M[0, 0], M[1, 0]); M = M.copy(); M[:, :2] *= sc / s0
                ov = overlay(c, M, base, l, "mouth" if kind == "mouth" else "eyes", k)
                out = (np.clip(np.dstack([ov[..., :3], ov[..., 3:]]) * 255, 0, 255)).astype(np.uint8)
                cv2.imwrite(f"{OUT}/{k}_{kind}_{names[i]}.png", cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA))
                cv2.imwrite(f"{OUT}/cell_{k}_{kind}_{names[i]}.png", c)
                info.append({"cell": names[i], "inliers": n, "ok": True, "scale": round(sc, 3)})
            reg[f"{k}_{kind}"] = {"cut": how, "cells": info}
    reg["jaw"] = jaw_drops()
    json.dump(reg, open(f"{OUT}/reg.json", "w"), indent=1)
    return reg

def jaw_drops():
    """lower-lip drop (px, base coords) of every mouth overlay, measured with MediaPipe on the composite"""
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=mpt.BaseOptions(model_asset_path=f"{S}/s5/mpmodel/face_landmarker.task"), num_faces=1, min_face_detection_confidence=0.2))
    out = {}
    for k in ("J", "M"):
        bn = BASE[k]; base = cv2.imread(f"{CX}/{bn}.png").astype(np.float32); l = LM[bn]
        for n in MOUTH:
            p = f"{OUT}/{k}_mouth_{n}.png"
            if not os.path.exists(p): continue
            o = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32); a = o[..., 3:4] / 255
            comp = np.clip(base * (1 - a) + o[..., :3] * a, 0, 255).astype(np.uint8)
            r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(comp, cv2.COLOR_BGR2RGB)))
            if r.face_landmarks:
                h, w = comp.shape[:2]; q = r.face_landmarks[0][17]
                out[f"{k}_{n}"] = round(q.y * h - l["lip_bot"][1], 1)
    return out

def pose_transform(base_name, pose_name):
    """affine base->pose from ECC on the head region (poses are edits of the base)"""
    b = cv2.imread(f"{CX}/{base_name}.png"); p = cv2.imread(f"{CX}/{pose_name}.png")
    l = LM[base_name]; ox = [q[0] for q in l["oval"]]; oy = [q[1] for q in l["oval"]]
    m = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(l["oval"], np.int32)], 255)
    m = cv2.dilate(m, np.ones((41, 41), np.uint8))
    g0 = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; g1 = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    Wm = np.eye(2, 3, dtype=np.float32)
    try:
        cc, Wm = cv2.findTransformECC(g0, g1, Wm, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
    except cv2.error:
        cc = 0.0
    return Wm.astype(np.float64), float(cc)      # maps base coords -> pose coords

if __name__ == "__main__":
    print(json.dumps(build(), indent=0)[:3000])
