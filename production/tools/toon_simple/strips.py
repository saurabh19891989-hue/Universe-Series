#!/usr/bin/env python3
"""Enlarged 12 fps face and hand strips per shot from the exported frames (every 2nd frame), labelled with frame numbers.
usage: strips.py RENDER_DIR OUT_DIR"""
import sys, os, cv2, numpy as np
R, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
FPS = 24
# shot: (name, first frame, last frame, face box (cx, cy, half), hand box (x0, y0, x1, y1))
SH = [("1_mira", 0, 100, (720, 390, 230), (560, 520, 1260, 1080)),
      ("2_jax", 101, 239, (1180, 400, 220), (640, 500, 1720, 1000)),
      ("3_mira_cu", 240, 321, (820, 520, 330), None),
      ("4_jax_cu", 322, 383, (1100, 520, 330), None),
      ("5_baron", 384, 515, (760, 420, 260), (120, 380, 620, 900))]
def tile(f, box, w=380):
    im = cv2.imread(f"{R}/frames/f_{f:04d}.jpg")
    if len(box) == 3: cx, cy, h = box; x0, y0, x1, y1 = cx - h, cy - h, cx + h, cy + h
    else: x0, y0, x1, y1 = box
    c = im[max(0, y0):y1, max(0, x0):x1]; c = cv2.resize(c, (w, int(w * c.shape[0] / c.shape[1])))
    cv2.putText(c, str(f), (6, 26), 0, 0.8, (0, 0, 0), 4); cv2.putText(c, str(f), (6, 26), 0, 0.8, (255, 255, 255), 2); return c
for name, a, b, fb, hb in SH:
    for kind, box in (("face", fb), ("hands", hb)):
        if box is None: continue
        ts = [tile(f, box) for f in range(a, b + 1, 2)]
        per = 8; rows = []
        for i in range(0, len(ts), per):
            row = ts[i:i + per]
            while len(row) < per: row.append(np.zeros_like(ts[0]))
            rows.append(np.hstack(row))
        full = np.vstack(rows)
        # split into pages of 4 rows so each page can be read at full size
        for p in range(0, len(rows), 4):
            cv2.imwrite(f"{O}/{name}_{kind}_p{p // 4}.jpg", np.vstack(rows[p:p + 4]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("ok")
