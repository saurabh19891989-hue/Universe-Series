#!/usr/bin/env python3
"""Head-locked canvas measurements for the face test (pass 4). usage: s6_measure.py OUTDIR
For every frame of each Mira/Jax/Baron line: the head canvas before any head transform. Measures
(a) nose-base x (base pixels, never touched), (b) chin-tip x: x of the lowest face-outline point on the midline band,
(c) mouth-centre x: midpoint of the leftmost/rightmost lip/mouth pixels in the mouth band,
(d) horizontal optical flow between consecutive canvases above the mouth and below it.
Writes measure.json and the stabilised strip video frames (enlarged head canvases)."""
import json, os, sys, math, numpy as np, cv2
OUT = sys.argv[1]; sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s6_facetest2 as T
B = T.B
res = {}; dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
os.makedirs(f"{OUT}/stab", exist_ok=True)
for si, sh in enumerate(T.SHOTS):
    k = sh["k"]; base = T.BASE[k]; l = B.LM[base]; (cx, cy), mw = l["mouth_c"], l["mouth_w"]
    nose_x = float(l["nose"][0]); L = sh["line"]
    a, b = int(L["start"] * 24) - 2, int((L["start"] + L["dur"]) * 24) + 3
    rows = []; prev = None; fx_above = []; fx_below = []
    ref = B.pic(base)[..., :3]
    lipcol = ref[int(l["lip_bot"][1] - 0.06 * mw), int(cx)]
    for f in range(a, b):
        t = f / 24; T.char(sh, t); c = T.CANVAS[0][..., :3]
        g = cv2.cvtColor((np.clip(c, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
        # mouth centre: lip-coloured or dark-interior pixels in the mouth band
        y0, y1 = int(cy - 0.25 * mw), int(l["lip_bot"][1] + 0.5 * mw); x0, x1 = int(cx - 0.8 * mw), int(cx + 0.8 * mw)
        band = c[y0:y1, x0:x1]
        mm = (np.linalg.norm(band - lipcol, axis=2) < 0.10)
        mm = cv2.morphologyEx(mm.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        cols = np.nonzero(mm.sum(0) > 1)[0]
        mcx = x0 + (cols.min() + cols.max()) / 2 if len(cols) else float("nan")
        if k in "JB":   # lip colour is unreliable under stubble/moustache: use the extent of the changed (moving) mouth
            # only the mouth opening itself (teeth, tongue, dark interior): bright teeth or dark/red interior inside the patch
            bandc = c[y0:y1, x0:x1]; lum = bandc.mean(2)
            d = ((lum > 0.80) | ((bandc[..., 0] - bandc[..., 1] > 0.25) & (lum < 0.45))) & (np.abs(bandc - ref[y0:y1, x0:x1]).sum(2) > 0.27)
            d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            cols2 = np.nonzero(d.sum(0) > 2)[0]
            mcx = x0 + (cols2.min() + cols2.max()) / 2 if len(cols2) > 5 else float("nan")
        # chin: the canvas alpha outline's lowest point in the midline +-0.6w band (subpixel by weighting)
        al = T.CANVAS[0][..., 3]
        sub = al[int(cy):int(l["chin"][1] + 0.8 * mw), int(cx - 0.6 * mw):int(cx + 0.6 * mw)]
        chin_x = float("nan")
        rows_y = np.nonzero((sub > 0.5).any(1))[0]
        if len(rows_y):
            ylow = rows_y.max(); xs = np.nonzero(sub[max(0, ylow - 3):ylow + 1] > 0.5)[1]; chin_x = cx - 0.6 * mw + xs.mean()
        # brow boxes: must not change at all (brows are the base drawing in every frame)
        bdiff = 0.0
        for bkey in ("brow_l", "brow_r"):
            bx0, by0, bx1, by1 = [int(v) for v in l[bkey]]
            bdiff = max(bdiff, float(np.abs(c[by0 - 4:by1 + 2, bx0 - 4:bx1 + 4] - ref[by0 - 4:by1 + 2, bx0 - 4:bx1 + 4]).max()))
        rows.append(dict(f=f, mouth_cx=round(float(mcx), 2), chin_x=round(float(chin_x), 2), brow_maxdiff=round(bdiff, 4), shape=T.mouth(sh, t)))
        if prev is not None:
            fl = dis.calc(prev, g, None)
            # above: nose and upper cheeks (between the eyes' lower lids and the top of the mouth patch)
            ab = fl[int(l["nose"][1] - 0.25 * mw):int(l["lip_top"][1] - 0.12 * mw), int(cx - mw):int(cx + mw), 0]
            # below/beside: jaw, chin and cheeks OUTSIDE the mouth patch (the patch is where the shape itself changes)
            pm = np.zeros(g.shape, bool)
            dmax = max(T.DROP[k].values())
            cv2.ellipse(pm.view(np.uint8), (int(cx), int((l["lip_top"][1] + l["lip_bot"][1] + dmax) / 2)), (int(0.62 * mw), int((l["lip_bot"][1] + dmax - l["lip_top"][1]) / 2 + 0.1 * mw)), 0, 0, 360, 1, -1)
            reg = np.zeros(g.shape, bool); reg[int(cy):int(l["chin"][1] + 0.3 * mw), int(cx - 1.1 * mw):int(cx + 1.1 * mw)] = True
            be = fl[..., 0][reg & ~pm]
            fx_above.append(float(np.percentile(np.abs(ab), 99))); fx_below.append(float(np.percentile(np.abs(be), 99)))
        prev = g
        if k in "MJ":
            crop = c[int(l["nose"][1] - 1.6 * mw):int(l["chin"][1] + 0.4 * mw), int(cx - 1.4 * mw):int(cx + 1.4 * mw)]
            cv2.imwrite(f"{OUT}/stab/{si}_{f:04d}.png", cv2.cvtColor((np.clip(crop, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    mcs = np.array([r["mouth_cx"] for r in rows]); chs = np.array([r["chin_x"] for r in rows])
    # canvas is base-picture scale; 1080p scale factor = screen face size / base face size
    c0, fh = B.face_geo(base); s1080 = sh["scale"] / fh
    res[f"shot{si + 1}_{k}"] = dict(frames=[a, b], nose_x=nose_x, scale_to_1080=round(s1080, 3),
        mouth_minus_nose_x=[round(float(np.nanmin(mcs - nose_x)), 2), round(float(np.nanmax(mcs - nose_x)), 2)],
        mouth_x_range_1080=round(float((np.nanmax(mcs) - np.nanmin(mcs)) * s1080), 2),
        chin_x_range_1080=round(float((np.nanmax(chs) - np.nanmin(chs)) * s1080), 2),
        brow_max_change_vs_base=max(r["brow_maxdiff"] for r in rows),
        rest_vs_talk_mouth_x_step_1080=round(float(abs(np.nanmedian([r["mouth_cx"] for r in rows if r["shape"] == "X"] or [np.nan]) - np.nanmedian([r["mouth_cx"] for r in rows if r["shape"] != "X"] or [np.nan])) * s1080), 2),
        flow_x_above_mouth_p99_max=round(max(fx_above), 2) if fx_above else 0,
        flow_x_below_mouth_p99_max=round(max(fx_below), 2) if fx_below else 0)
json.dump(res, open(f"{OUT}/measure.json", "w"), indent=1)
print(json.dumps(res, indent=1))
