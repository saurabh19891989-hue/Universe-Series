#!/usr/bin/env python3
"""Cut rigid arm pieces from a character's own gesture drawings (sample 7).
Each piece = the gesture drawing, warped into the BASE close-up's coordinates, masked to where it differs from
the base (arm, hand, held prop), split into separate arms. Saved as RGBA PNG (base coords) + pieces.json."""
import sys, json, numpy as np, cv2
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon"); sys.argv = ["x", "/tmp/x"]
import s6_face as F
S = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
CX = f"{S}/cx/s5"; OUT = f"{S}/s5/pieces"
clip_only = False
def green(a): f = a.astype(np.float32); return (f[..., 1] - np.maximum(f[..., 0], f[..., 2])) > 40
def to_base(base, pose):
    Tm, cc = F.pose_transform(base, pose); b = cv2.imread(f"{CX}/{base}.png"); p = cv2.imread(f"{CX}/{pose}.png")
    return cv2.warpAffine(p, cv2.invertAffineTransform(Tm), (b.shape[1], b.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 255, 0)), b, cc
def cut(base, pose, ref, name, split_x=None, ymin=0, thr=80, close=9, opn=25, clip=None):
    p, b, cc = to_base(base, pose)
    r = b if ref == base else to_base(base, ref)[0]
    d = ((np.abs(p.astype(int) - r).sum(2) > thr) & ~green(p)).astype(np.uint8); d[:ymin] = 0
    # never the head: a piece may not take the face/hair region
    l = F.LM[base]; hm = np.zeros(d.shape, np.uint8); cv2.fillPoly(hm, [np.array(l["oval"], np.int32)], 1)
    d[cv2.dilate(hm, np.ones((61, 61), np.uint8)) > 0] = 0
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8)); d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((opn, opn), np.uint8))   # thin ragged costume bits drop out
    k, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    big = [i for i in range(1, k) if st[i, 4] > 3000]
    parts = {}
    groups = [("L", [i for i in big if st[i, 0] + st[i, 2] / 2 < split_x]), ("R", [i for i in big if st[i, 0] + st[i, 2] / 2 >= split_x])] if split_x else [("A", big)]
    for side, ids in groups:
        if not ids: continue
        m = np.isin(lab, ids).astype(np.uint8)
        if clip is not None:
            cm = np.zeros_like(m); cv2.fillPoly(cm, [np.array(clip, np.int32)], 1); m = cm if clip_only else m & cm
        cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m = np.zeros_like(m); cv2.drawContours(m, cnts, -1, 1, -1)
        a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
        a *= (~green(p)).astype(np.float32)
        if clip_only:   # outline of the clip follows the drawn arm: keep only pixels that differ from the ref OR are arm-coloured
            pass
        rgba = np.dstack([p, (a * 255).astype(np.uint8)])
        fn = f"{OUT}/{name}_{side}.png"; cv2.imwrite(fn, rgba)
        ys, xs = np.nonzero(m); parts[side] = dict(file=fn, bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())])
    return parts, cc
if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    P = {}
    P["plea"], _ = cut("J5_cu", "JG_plea", "J5_cu", "plea", split_x=1000)
    P["plea2"], _ = cut("J5_cu", "JG2_plea2", "J5_cu", "plea2", split_x=1000)
    P["form"], _ = cut("M5_cu", "MG_form", "M5_cu", "form")
    clip_only = True   # tap: the arm crosses her torso (indigo on indigo), so the piece is the drawn arm outline itself
    P["tap"], _ = cut("M5_cu", "MG_tap", "MG_form", "tap", thr=60, close=41, opn=11,
                      clip=[(425, 398), (480, 392), (610, 440), (680, 600), (760, 650), (1000, 860), (1010, 941), (830, 941), (700, 720), (610, 640), (470, 560), (430, 470)])
    clip_only = False
    P["stamp"], _ = cut("M5_cu", "M7_stamp", "M5_cu", "stamp")
    P["page"], _ = cut("M5_cu", "M7_page", "M5_cu", "page")
    # Jax walk-up: both arms from the knee-up drawing (vs the same drawing with the arms removed)
    a = cv2.imread(f"{CX}/J7_knee.png"); b = cv2.imread(f"{CX}/J7_knee_noarms.png")
    d = ((np.abs(a.astype(int) - b).sum(2) > 90) & ~green(a)).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    P["walk"] = {}
    for side, cond in (("L", lambda i: st[i, 0] < 700 and st[i, 1] > 250), ("R", lambda i: st[i, 0] > 900 and st[i, 1] > 300)):
        ids = [i for i in range(1, k) if st[i, 4] > 3000 and cond(i)]
        m = np.isin(lab, ids).astype(np.uint8)
        cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m = np.zeros_like(m); cv2.drawContours(m, cnts, -1, 1, -1)
        al = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0) * (~green(a))
        fn = f"{OUT}/walk_{side}.png"; cv2.imwrite(fn, np.dstack([a, (al * 255).astype(np.uint8)])); P["walk"][side] = dict(file=fn)
    json.dump(P, open(f"{OUT}/pieces.json", "w"), indent=1); print(json.dumps(P))
