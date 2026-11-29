#!/usr/bin/env python3
"""The +-1 px check, measured on rendered head canvases for every frame of the test.
For each frame: (1) mouth centre x = centre of the drawn mouth's own pixels (alpha bbox) -> vs nose-base x;
(2) visible mouth (Jax, Mira): bbox centre of the pixels that change when the features are drawn, inside the mouth box;
(3) chin x shift: phase correlation of the chin patch (as rendered, with the jaw drop) against the still head;
(4) nose x shift: same for the nose patch of the finished head (features drawn).
All in head-canvas pixels (K=2 x picture pixels); reported also in picture pixels. Writes OUT/measure.json.
usage: measure.py OUT"""
import sys, os, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import RIGS, K, RIG
import face as F
_a = sys.argv[:]; sys.argv = [sys.argv[0], sys.argv[1]]
import render as Rr
sys.argv = _a
OUT = sys.argv[1]
def patch_dx(a, b):
    a = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2GRAY).astype(np.float32); b = cv2.cvtColor(b[..., :3], cv2.COLOR_RGB2GRAY).astype(np.float32)
    win = cv2.createHanningWindow(a.shape[::-1], cv2.CV_32F)
    (dx, dy), _ = cv2.phaseCorrelate(a, b, win); return dx, dy
rows = []
nf = int(Rr.DUR * Rr.FPS)
still = {}
for i in range(nf):
    t = i / Rr.FPS; sh = Rr.shot_at(t); c = sh["k"]; r = RIGS[c]
    st = Rr.face_state(sh, t); p = Rr.pose_from(sh["pose"], t, "blank"); body = Rr.body(c, p)
    nx = r["nose_base"][0] * K
    mo, (x0, y0) = F.mouth_only(c, st)
    ys, xs = np.nonzero(mo[..., 3] > 20)
    mcx = (xs.min() + xs.max() + 1) / 2 + x0 if len(xs) else float("nan")
    full = F.render_head(c, body, st); bare = F.render_head(c, body, st, features=False)
    if c not in still: still[c] = F.render_head(c, Rr.body(c, "blank"), dict(mouth="X", jaw=0, lift=0), features=False)
    cx, cy = r["chin"][0] * K, r["chin"][1] * K; s = 24 * K
    chin_dx, chin_dy = patch_dx(still[c][cy - s:cy + s, cx - s:cx + s], bare[cy - s:cy + s, cx - s:cx + s])
    ny = r["nose_base"][1] * K; ns = 18 * K
    nose_dx, _ = patch_dx(still[c][ny - 2 * ns:ny, nx - ns:nx + ns], full[ny - 2 * ns:ny, nx - ns:nx + ns])
    vis = float("nan")
    if c != "baron":
        mc = r["mouth"]["c"]; hw = r["mouth"]["hw"] * K * 1.4
        bx0, bx1, by0, by1 = int(mc[0] * K - hw), int(mc[0] * K + hw), int(mc[1] * K - hw * 0.8), int(mc[1] * K + hw * 1.2)
        d = np.abs(full[by0:by1, bx0:bx1, :3].astype(int) - bare[by0:by1, bx0:bx1, :3].astype(int)).max(2) > 30
        yy, xx = np.nonzero(d)
        if len(xx): vis = (xx.min() + xx.max() + 1) / 2 + bx0
    rows.append(dict(f=i, t=round(t, 3), char=c, mouth=st["mouth"], nose_x=nx, mouth_cx=mcx, mouth_dx=mcx - nx,
                     visible_mouth_dx=vis - nx, chin_dx=chin_dx, chin_dy=chin_dy, nose_dx=nose_dx))
json.dump(rows, open(f"{OUT}/measure.json", "w"), indent=0)
def mx(k): v = [abs(r[k]) for r in rows if r[k] == r[k]]; return max(v) if v else float("nan")
for c in RIGS:
    rr = [r for r in rows if r["char"] == c]
    print(c, len(rr), "frames | max |mouth-nose| %.2f | max |visible mouth-nose| %s | max |chin dx| %.3f (jaw dy up to %.1f) | max |nose dx| %.3f   (head-canvas px; /2 = picture px)" % (
        max(abs(r["mouth_dx"]) for r in rr), ("%.2f" % max(abs(r["visible_mouth_dx"]) for r in rr)) if c != "baron" else "n/a (under moustache)",
        max(abs(r["chin_dx"]) for r in rr), max(abs(r["chin_dy"]) for r in rr), max(abs(r["nose_dx"]) for r in rr)))
