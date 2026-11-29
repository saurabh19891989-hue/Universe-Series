#!/usr/bin/env python3
"""Motion profile (mean optical-flow magnitude over the character, per frame), spikes > 3x local median,
and dead stretches (character region nearly still > 0.5 s). usage: s7_check.py picture.mp4 shotlist.json out.json"""
import sys, json, numpy as np, cv2
v, sl, outp = sys.argv[1:4]; SL = json.load(open(sl))
cap = cv2.VideoCapture(v); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(cv2.cvtColor(cv2.resize(f[:1000], (960, 500)), cv2.COLOR_BGR2GRAY))
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
cuts = set(int(round(c * 24)) for c in SL["cuts_s"])
REG = {"wide": (300, 80, 480, 260), "walk": (140, 0, 700, 500), "track": (180, 0, 600, 500), "ots": (420, 0, 960, 500), "cu_M": (0, 0, 860, 500), "cu_J": (0, 0, 960, 500)}
res = {}
for s in SL["shots"]:
    a, b = int(round(s["start_s"] * 24)), int(round(s["end_s"] * 24))
    key = s["kind"] if s["kind"] != "cu" else f"cu_{s['who']}"
    x0, y0, x1, y1 = REG[key]
    mags = []
    for i in range(a + 1, min(b, len(fr))):
        f = dis.calc(np.ascontiguousarray(fr[i - 1][y0:y1, x0:x1]), np.ascontiguousarray(fr[i][y0:y1, x0:x1]), None)
        mags.append(float(np.linalg.norm(f, axis=2).mean()))
    m = np.array(mags); spikes = []
    for j in range(len(m)):
        loc = np.median(np.r_[m[max(0, j - 6):j], m[j + 1:j + 7]]) if len(m) > 3 else 0
        if m[j] > max(0.3, 3 * loc): spikes.append((a + 1 + j, round(m[j], 2), round(float(loc), 2)))
    dead = []; run = 0
    for j, x in enumerate(m):
        if x < 0.04: run += 1
        else:
            if run > 12: dead.append((a + 1 + j - run, run))
            run = 0
    if run > 12: dead.append((a + 1 + len(m) - run, run))
    res[s["id"]] = dict(frames=[a, b], mean=round(float(m.mean()), 3), median=round(float(np.median(m)), 3), spikes=spikes, dead_runs=dead)
json.dump(res, open(outp, "w"), indent=1); print(json.dumps(res, indent=0))
