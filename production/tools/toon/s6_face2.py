#!/usr/bin/env python3
"""Head-locked talking face (sample 6, face pass 4).

Root cause of the sliding face (pass 3): every mouth cell was a whole lower-face patch (lips + chin + jaw)
registered on its own with a free similarity transform, so the chin and jaw of each cell landed a few
pixels off sideways / rotated against the base nose and eyes.

Now:
- ONE transform per chart (the rest cell's registration), plus a per-cell pure translation found by
  template-matching the NOSE (which is identical in every cell), so cells line up to each other once and
  for all. No per-cell rotation or scale.
- From a mouth cell only the MOUTH is taken (lips, opening, teeth, tongue): a small patch on the face midline.
- The jaw, chin, cheeks and stubble are the BASE drawing, moved by a purely vertical warp (jaw drop per
  shape, measured from the cell's lower lip), falling off to zero at the cheeks and below the chin.
- Eye cells: same frozen chart transform + nose-anchored translation; patch covers eyes and brows only.
Everything is composited in the base (head) canvas; the renderer then transforms the finished head once.
usage: s6_face2.py   (writes SCRATCH/s5/s6f2/<k>_<kind>_<name>.png warped cells + align.json)"""
import json, os, numpy as np, cv2
S = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
CX = f"{S}/cx/s5"; OUT = f"{S}/s5/s6f2"
LM = json.load(open(f"{S}/s5/lm_all.json"))
import s6_face as F
BASE = F.BASE
CHARTS = {"mouth": (3, 3, F.MOUTH), "eyes": (3, 4, F.EYES), "eyes2": (3, 4, F.EYES2)}
REST = {"mouth": "X", "eyes": "open", "eyes2": "hleft"}

def nose_box(l, w):
    nx, ny = l["nose"]; return int(nx - 0.45 * w), int(ny - 0.55 * w), int(nx + 0.45 * w), int(ny + 0.10 * w)

def register_translation(cell, base, roi, M0, exclude_boxes):
    """same rotation/scale as M0; translation = median of SIFT matches that lie OUTSIDE the eyes and brows
    (hair, forehead, nose bridge, cheeks do not change between eye cells)"""
    x0, y0, x1, y1 = roi
    b = cv2.cvtColor(base[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY); c = cv2.cvtColor(cell, cv2.COLOR_BGR2GRAY)
    cm = (~F.green(cell)).astype(np.uint8) * 255
    kb, db = F.SIFT.detectAndCompute(b, None); kc, dc = F.SIFT.detectAndCompute(c, cm)
    if db is None or dc is None: return None
    m = cv2.BFMatcher().knnMatch(dc, db, k=2)
    good = [a for a, bb in (p for p in m if len(p) == 2) if a.distance < 0.75 * bb.distance]
    src = np.float32([kc[g.queryIdx].pt for g in good]); dst = np.float32([kb[g.trainIdx].pt for g in good]) + [x0, y0]
    keep = np.ones(len(dst), bool)
    for (ex0, ey0, ex1, ey1) in exclude_boxes:
        keep &= ~((dst[:, 0] > ex0) & (dst[:, 0] < ex1) & (dst[:, 1] > ey0) & (dst[:, 1] < ey1))
    if keep.sum() < 6: return None
    pred = src[keep] @ M0[:, :2].T
    t = np.median(dst[keep] - pred, axis=0)
    M = M0.copy(); M[:, 2] = t
    return M

def build_eyes():
    """eye charts: one frozen rotation/scale (the open cell's), per-cell translation from non-eye features"""
    info = {}
    for k, bn in BASE.items():
        base = cv2.imread(f"{CX}/{bn}.png"); l = LM[bn]; w = l["mouth_w"]; h, wd = base.shape[:2]
        ox = [p[0] for p in l["oval"]]; oy = [p[1] for p in l["oval"]]; pad = 0.25 * (max(ox) - min(ox))
        roi = (int(max(0, min(ox) - pad)), int(max(0, min(oy) - pad)), int(min(wd, max(ox) + pad)), int(min(h, max(oy) + pad)))
        ex = []
        for e, bw in (("eye_l", "brow_l"), ("eye_r", "brow_r")):
            a, b_ = l[e], l[bw]; px = 0.4 * (a[2] - a[0])
            ex.append((min(a[0], b_[0]) - px, b_[1] - px, max(a[2], b_[2]) + px, a[3] + px))
        for kind in ("eyes", "eyes2"):
            rows, cols, names = CHARTS[kind]; p = f"{CX}/FC_{kind}_{k}.png"
            if not os.path.exists(p): continue
            cells, _ = F.cells(p, rows, cols)
            ir = names.index("open") if kind == "eyes" else 0
            M0, _ = F.register(cells[ir], base, roi)
            if kind == "eyes2":   # same chart scale as the main eye chart's open cell
                M0e = info.get(f"{k}_eyesM0")
                if M0e is not None: M0 = np.array(M0e)
            info[f"{k}_{kind}M0"] = M0.tolist()
            for name, c in zip(names, cells):
                M = register_translation(c, base, roi, M0, ex)
                if M is None: continue
                wc = cv2.warpAffine(c, M, (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                cv2.imwrite(f"{OUT}/{k}_eye_{name}.png", wc)
    return info

def build():
    os.makedirs(OUT, exist_ok=True); info = {}
    for k, bn in BASE.items():
        base = cv2.imread(f"{CX}/{bn}.png"); l = LM[bn]; w = l["mouth_w"]; h, wd = base.shape[:2]
        ox = [p[0] for p in l["oval"]]; oy = [p[1] for p in l["oval"]]; pad = 0.25 * (max(ox) - min(ox))
        roi = (int(max(0, min(ox) - pad)), int(max(0, min(oy) - pad)), int(min(wd, max(ox) + pad)), int(min(h, max(oy) + pad)))
        for kind, (rows, cols, names) in CHARTS.items():
            p = f"{CX}/FC_{kind}_{k}.png"
            if not os.path.exists(p): continue
            cells, _ = F.cells(p, rows, cols)
            ir = names.index(REST[kind])
            M0, n0 = F.register(cells[ir], base, roi)
            if M0 is None: print("no registration", k, kind); continue
            # the nose of the rest cell, in base coordinates, is the template every cell is pinned to
            ref = cv2.warpAffine(cells[ir], M0, (wd, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if kind != "mouth":   # eye charts: their crop ends at the nose tip; pin on the nose bridge + inner cheeks
                nx, ny = l["nose"]; x0, y0, x1, y1 = int(nx - 0.6 * w), int(ny - 0.9 * w), int(nx + 0.4 * w), int(ny - 0.05 * w)
            else: x0, y0, x1, y1 = nose_box(l, w)
            tpl = cv2.cvtColor(ref[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
            rec = {}
            for name, c in zip(names, cells):
                Mc, n = F.register(c, base, roi)            # only used as a coarse start
                Mc = M0.copy() if Mc is None else Mc
                Mfix = M0.copy(); Mfix[:, 2] = Mc[:, 2] + (M0[:, :2] - Mc[:, :2]) @ np.array([0, 0])  # rest rotation/scale
                # coarse: same scale/rotation as the rest cell, translation from this cell's own fit
                Mfix[:, 2] = Mc[:, 2]
                wc = cv2.warpAffine(c, Mfix, (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                # fine: pure translation from template-matching the nose, sub-pixel by parabola fit
                pad2 = 30; sx0, sy0 = max(0, x0 - pad2), max(0, y0 - pad2)
                srch = cv2.cvtColor(wc[sy0:y1 + pad2, sx0:x1 + pad2], cv2.COLOR_BGR2GRAY)
                r = cv2.matchTemplate(srch, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
                def sub(a, i):
                    if 0 < i < len(a) - 1:
                        d = a[i - 1] - 2 * a[i] + a[i + 1]; return i + (0.5 * (a[i - 1] - a[i + 1]) / d if d != 0 else 0)
                    return float(i)
                px = sub(r[ml[1]], ml[0]); py = sub(r[:, ml[0]], ml[1])
                dx, dy = (sx0 + px) - x0, (sy0 + py) - y0
                Mfix[:, 2] -= [dx, dy]
                wc = cv2.warpAffine(c, Mfix, (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                cv2.imwrite(f"{OUT}/{k}_{kind}_{name}.png", wc)
                rec[name] = {"nose_match": round(float(mv), 3), "shift": [round(float(dx), 2), round(float(dy), 2)]}
            info[f"{k}_{kind}"] = rec
        # one frozen chart-level shift so the chart's REST lips sit exactly on the base lips (corner midpoint and
        # lip centre line); applied identically to every mouth cell
        def lips_box(img):
            cx_, cy_ = l["mouth_c"]; y0, y1 = int(cy_ - 0.35 * w), int(cy_ + 0.45 * w); x0, x1 = int(cx_ - 0.9 * w), int(cx_ + 0.9 * w)
            ref = base[int(l["lip_bot"][1] - 0.06 * w), int(cx_)].astype(np.float32)
            m = np.linalg.norm(img[y0:y1, x0:x1].astype(np.float32) - ref, axis=2) < 40
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            k_, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
            if k_ < 2: return None
            i = 1 + int(np.argmax(st[1:, 4])); x, y, ww, hh = st[i, :4]
            return x0 + x + ww / 2, y0 + y + hh / 2
        bb = lips_box(base); cb = lips_box(cv2.imread(f"{OUT}/{k}_mouth_X.png"))
        if k != "B" and bb and cb:
            sx, sy = bb[0] - cb[0], bb[1] - cb[1]
            for name in F.MOUTH:
                pth = f"{OUT}/{k}_mouth_{name}.png"; im = cv2.imread(pth)
                cv2.imwrite(pth, cv2.warpAffine(im, np.float64([[1, 0, sx], [0, 1, sy]]), (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
            info[f"{k}_chart_shift"] = [round(float(sx), 2), round(float(sy), 2)]
            # midline lock: the lips of every shape are centred on the base lip midpoint (x only; the jaw does the rest)
            lock = {}
            Xc = cv2.imread(f"{OUT}/{k}_mouth_X.png").astype(np.float32)
            def changed_mid(im):
                """midpoint of the columns where this shape differs from the rest shape (the moving mouth)"""
                cx_, cy_ = l["mouth_c"]; y0, y1 = int(cy_ - 0.3 * w), int(cy_ + 0.8 * w); x0, x1 = int(cx_ - 0.9 * w), int(cx_ + 0.9 * w)
                d = np.abs(im[y0:y1, x0:x1].astype(np.float32) - Xc[y0:y1, x0:x1]).sum(2) > 70
                d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
                cols = np.nonzero(d.sum(0) > 2)[0]
                return (x0 + (cols.min() + cols.max()) / 2) if len(cols) > 5 else None
            target = changed_mid(cv2.imread(f"{OUT}/{k}_mouth_C.png")) if k == "J" else None   # shapes centred on each other
            for name in F.MOUTH:
                pth = f"{OUT}/{k}_mouth_{name}.png"; im = cv2.imread(pth)
                if name == "X": continue
                if k == "J":
                    cm = changed_mid(im)
                    if cm is None: continue
                    dx = target - cm
                else:
                    cbx = lips_box(im)
                    if cbx is None: continue
                    dx = bb[0] - cbx[0]
                if abs(dx) > 0.15 * w: continue
                cv2.imwrite(pth, cv2.warpAffine(im, np.float64([[1, 0, dx], [0, 1, 0]]), (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
                lock[name] = round(float(dx), 2)
            info[f"{k}_midline_lock_dx"] = lock
        # lower-lip drop per mouth shape (base px): lowest row, near the midline, where the cell differs from rest
        cx, cy = l["mouth_c"]
        def lower_lip(img):
            """lowest row of lip-coloured pixels in a narrow band on the midline (the lower lip's bottom edge)"""
            X0 = cv2.imread(f"{OUT}/{k}_mouth_X.png").astype(np.float32)
            y0 = int(cy - 0.1 * w); y1 = int(cy + 0.75 * w); x0, x1 = int(cx - 0.12 * w), int(cx + 0.12 * w)
            ref = X0[int(l["lip_bot"][1] - 0.06 * w), int(cx)]          # base lower-lip colour
            band = img[y0:y1, x0:x1]
            m = np.linalg.norm(band - ref, axis=2) < 45
            rows = np.nonzero(m.mean(1) > 0.35)[0]
            return y0 + rows.max() if len(rows) else None
        drops = {}; X = cv2.imread(f"{OUT}/{k}_mouth_X.png").astype(np.float32); bx = lower_lip(X)
        for name in F.MOUTH:
            c = cv2.imread(f"{OUT}/{k}_mouth_{name}.png").astype(np.float32); cl = lower_lip(c)
            drops[name] = round(float(max(0.0, min(0.42 * w, (cl - bx) if (cl is not None and bx is not None) else 0))), 1)
        info[f"{k}_drop"] = drops
    json.dump(info, open(f"{OUT}/align.json", "w"), indent=1)
    return info

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["mid"]:
        print(build_mid()); raise SystemExit
    if sys.argv[1:] == ["eyes"]:
        build_eyes(); print("eyes done"); raise SystemExit
    i = build()
    for k, v in i.items():
        if k.endswith("drop"): print(k, v)
        elif isinstance(v, dict) and all(isinstance(x, dict) for x in v.values()): print(k, "min nose match", min(x["nose_match"] for x in v.values()), "max |dx|", max(abs(x["shift"][0]) for x in v.values()))

MIDN = ["XC", "CD", "DE", "EX", "XG", "GC", "HC", "BC", "R2"]
def build_mid():
    """half-way mouth charts (FC_mouth2_<k>): same discipline as the main chart. The chart's own rest cell (R2) is
    registered once; every cell is pinned by the nose (translation only); one chart-level shift puts the rest
    lips on the base lips; each shape is centred like the main chart's shapes."""
    info = json.load(open(f"{OUT}/align.json"))
    for k in ("M", "J"):
        bn = BASE[k]; base = cv2.imread(f"{CX}/{bn}.png"); l = LM[bn]; w = l["mouth_w"]; h, wd = base.shape[:2]
        ox = [p[0] for p in l["oval"]]; oy = [p[1] for p in l["oval"]]; pad = 0.25 * (max(ox) - min(ox))
        roi = (int(max(0, min(ox) - pad)), int(max(0, min(oy) - pad)), int(min(wd, max(ox) + pad)), int(min(h, max(oy) + pad)))
        cells, _ = F.cells(f"{CX}/FC_mouth2_{k}.png", 3, 3)
        M0, n0 = F.register(cells[8], base, roi)
        x0, y0, x1, y1 = nose_box(l, w)
        ref = cv2.warpAffine(cells[8], M0, (wd, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        tpl = cv2.cvtColor(ref[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
        warped = {}
        for name, c in zip(MIDN, cells):
            Mc, n = F.register(c, base, roi); Mf = M0.copy()
            if Mc is not None: Mf[:, 2] = Mc[:, 2]
            wc = cv2.warpAffine(c, Mf, (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            pad2 = 30; sx0, sy0 = max(0, x0 - pad2), max(0, y0 - pad2)
            r = cv2.matchTemplate(cv2.cvtColor(wc[sy0:y1 + pad2, sx0:x1 + pad2], cv2.COLOR_BGR2GRAY), tpl, cv2.TM_CCOEFF_NORMED)
            _, mv, _, ml = cv2.minMaxLoc(r)
            Mf[:, 2] -= [sx0 + ml[0] - x0, sy0 + ml[1] - y0]
            warped[name] = cv2.warpAffine(c, Mf, (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        # chart-level shift: this chart's rest lips onto the MAIN chart's (already aligned) rest lips
        Xmain = cv2.imread(f"{OUT}/{k}_mouth_X.png")
        cx_, cy_ = l["mouth_c"]
        def lips_c(img):
            yA, yB, xA, xB = int(cy_ - 0.35 * w), int(cy_ + 0.45 * w), int(cx_ - 0.9 * w), int(cx_ + 0.9 * w)
            refc = base[int(l["lip_bot"][1] - 0.06 * w), int(cx_)].astype(np.float32)
            m = (np.linalg.norm(img[yA:yB, xA:xB].astype(np.float32) - refc, axis=2) < 45).astype(np.uint8)
            m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            kk, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
            if kk < 2: return None
            i = 1 + int(np.argmax(st[1:, 4])); x, y, ww, hh = st[i, :4]; return xA + x + ww / 2, yA + y + hh / 2
        a, b = lips_c(Xmain), lips_c(warped["R2"])
        sx, sy = (a[0] - b[0], a[1] - b[1]) if (a and b) else (0, 0)
        if k == "J": sx = sy = 0.0
        if k == "J":   # stubble defeats the lip-colour finder: pin by the moustache/nose region against the main rest cell
            tplm = cv2.cvtColor(Xmain[int(cy_ - 0.6 * w):int(cy_ - 0.05 * w), int(cx_ - 0.8 * w):int(cx_ + 0.6 * w)], cv2.COLOR_BGR2GRAY)
            srch = cv2.cvtColor(warped["R2"][int(cy_ - 0.6 * w) - 20:int(cy_ - 0.05 * w) + 20, int(cx_ - 0.8 * w) - 20:int(cx_ + 0.6 * w) + 20], cv2.COLOR_BGR2GRAY)
            _, _, _, ml = cv2.minMaxLoc(cv2.matchTemplate(srch, tplm, cv2.TM_CCOEFF_NORMED)); sx, sy = 20 - ml[0], 20 - ml[1]
        rec = {"chart_shift": [round(float(sx), 2), round(float(sy), 2)]}
        for name, im in warped.items():
            im = cv2.warpAffine(im, np.float64([[1, 0, sx], [0, 1, sy]]), (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            if k == "M" and name != "R2":
                c2 = lips_c(im)
                if c2 and a and abs(a[0] - c2[0]) < 0.15 * w:
                    im = cv2.warpAffine(im, np.float64([[1, 0, a[0] - c2[0]], [0, 1, 0]]), (wd, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            cv2.imwrite(f"{OUT}/{k}_mouth_{name}.png", im)
        # lower-lip drop: halfway between the neighbours' measured drops
        D = info[f"{k}_drop"]
        pair = {"XC": ("X", "C"), "CD": ("C", "D"), "DE": ("D", "E"), "EX": ("E", "X"), "XG": ("X", "G"), "GC": ("G", "C"), "HC": ("H", "C"), "BC": ("B", "C"), "R2": ("X", "X")}
        for name, (p, q) in pair.items(): D[name] = round((D.get(p, 0) + D.get(q, 0)) / 2, 1)
        info[f"{k}_drop"] = D; info[f"{k}_mid"] = rec
    json.dump(info, open(f"{OUT}/align.json", "w"), indent=1)
    return {k: info[f"{k}_mid"] for k in ("M", "J")}
