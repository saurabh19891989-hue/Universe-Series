#!/usr/bin/env python3
"""Face check sheets: every mouth shape and the eye/brow layers on the head. usage: chart.py OUTDIR"""
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import RIG, RIGS, K
import face as F
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def crop(img, r, pad=70):
    nx, ny = r["nose_base"]; s = 170 if r["mouth"]["style"] != "under" else 210
    x0, y0 = int((nx - s) * K), int((ny - s * 1.05) * K); x1, y1 = int((nx + s) * K), int((ny + s * 0.95) * K)
    c = img[y0:y1, x0:x1].astype(np.float32) / 255; bg = np.full(c.shape[:2] + (3,), (0.85, 0.85, 0.85), np.float32)
    return np.ascontiguousarray(((bg * (1 - c[..., 3:]) + c[..., :3] * c[..., 3:]) * 255).astype(np.uint8))
def mouth_state(m):
    return dict(mouth=m, size=1.0, lid=0.0, gaze=(0, 0), brow=(0, 0, 0), jaw=F.JAW[m] * 4.0, lift=F.JAW[m] * 9 + (2 if m in "BG" else 0))
for c in sys.argv[2:] or list(RIGS):
    r = RIGS[c]; body = cv2.cvtColor(cv2.imread(f"{RIG}/{c}_blank.png", cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    tiles = []
    for m in "XSABCDEFGH":
        t = crop(F.render_head(c, body, mouth_state(m)), r); cv2.putText(t, m, (10, 40), 0, 1.2, (0, 0, 0), 2); tiles.append(t)
    for lid, lab in [(-0.15, "wide"), (0.3, "lid .3"), (0.6, "lid .6"), (0.85, "lid .85"), (1.0, "closed")]:
        t = crop(F.render_head(c, body, dict(mouth="X", lid=lid, gaze=(0, 0), brow=(0, 0, 0))), r); cv2.putText(t, lab, (10, 40), 0, 1.2, (0, 0, 0), 2); tiles.append(t)
    for g, b, lab in [((-1, 0), (0, 0, 0), "look L"), ((1, 0), (0, 0, 0), "look R"), ((0, 0), (6, 0, 0), "brows up"), ((0, 0), (0, 4, 0), "worried"), ((0, 0), (0, 0, 5), "cross")]:
        t = crop(F.render_head(c, body, dict(mouth="X", lid=0, gaze=g, brow=b)), r); cv2.putText(t, lab, (10, 40), 0, 1.2, (0, 0, 0), 2); tiles.append(t)
    rows = [np.hstack(tiles[i:i + 5]) for i in range(0, 20, 5)]
    cv2.imwrite(f"{OUT}/{c}_chart.png", cv2.cvtColor(np.vstack(rows).astype(np.uint8), cv2.COLOR_RGB2BGR))
    print(c, "ok")
