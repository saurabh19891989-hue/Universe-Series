#!/usr/bin/env python3
"""Deliverable sheets: 12 full-size frames and the designs sheet (master | variant B | simple, face + half-body,
plus mouth chart and eye layers per character). usage: sheets.py RENDER_DIR"""
import sys, os, shutil, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import R, P, RIG, SCR
R_ = sys.argv[1]
FR = f"{R}/samples/e01/sample6-facetest-simple-frames"; os.makedirs(FR, exist_ok=True)
# 4 per character: two mouth shapes mid-word, a blink in-between, the gesture's middle drawing
PICK = {"mira_mid1": 44, "mira_mid2": 276, "mira_blink": 282, "mira_gesture": 39,
        "jax_mid1": 336, "jax_mid2": 148, "jax_blink": 373, "jax_gesture": 142,
        "baron_mid1": 412, "baron_mid2": 432, "baron_blink": 420, "baron_gesture": 398}
for n, f in PICK.items(): shutil.copy(f"{R_}/frames/f_{f:04d}.jpg", f"{FR}/{n}.jpg")
S5 = f"{SCR}/cx/s5"
def fit(im, w, h, bg=(235, 235, 235)):
    k = min(w / im.shape[1], h / im.shape[0]); r = cv2.resize(im, (int(im.shape[1] * k), int(im.shape[0] * k)), interpolation=cv2.INTER_AREA)
    o = np.full((h, w, 3), bg, np.uint8); y, x = (h - r.shape[0]) // 2, (w - r.shape[1]) // 2; o[y:y + r.shape[0], x:x + r.shape[1]] = r; return o
def lab(im, t):
    cv2.putText(im, t, (10, 30), 0, 0.9, (255, 255, 255), 4); cv2.putText(im, t, (10, 30), 0, 0.9, (20, 20, 20), 2); return im
def onbg(path):
    a = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    return ((a[..., :3] * a[..., 3:] + 0.92 * (1 - a[..., 3:])) * 255).astype(np.uint8)
rows = []
CHART = f"{os.path.dirname(R_)}/chart"
for c in ("jax", "mira", "baron"):
    m = cv2.imread(f"{R}/assets/characters/{c}/master.jpg"); vb = cv2.imread(f"{S5}/{c}_B.png")
    sh = cv2.imread(f"{P}/{c}_sheet.png"); med = cv2.imread(f"{P}/{c}_med.png")
    h = 520
    row = [lab(fit(m, 420, h), f"{c}: locked master"), lab(fit(vb, 700, h), "variant B"),
           lab(fit(sh, 700, h), "SIMPLE design"), lab(fit(med[0:700, 380:1300], 520, h), "SIMPLE half-body"),
           lab(fit(onbg(f"{RIG}/{c}_blank.png")[0:1300, 900:2500], 520, h), "rig head: features removed")]
    rows.append(np.hstack(row))
    ch = cv2.imread(f"{CHART}/{c}_chart.png"); W_ = sum(r.shape[1] for r in row); hh = 1000
    cw = int(ch.shape[1] * hh / ch.shape[0])
    fr = cv2.imread(f"{FR}/{c}_mid1.jpg")
    rows.append(np.hstack([lab(fit(ch, cw, hh, (40, 40, 40)), "mouths X S A B C D E F G H / lids wide .3 .6 .85 closed / gaze L, R, brows up, worried, cross"),
                           lab(fit(fr, W_ - cw, hh, (40, 40, 40)), "in the test (full frame)")]))
sheet = np.vstack(rows)
cv2.imwrite(f"{R}/samples/e01/E01-sample6-simple-designs.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
print(sheet.shape)
