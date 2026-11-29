#!/usr/bin/env python3
"""SIMPLE-style face rig: eyes, brows and mouths are vector shapes drawn in code (Skia) on the blank head, in the
character's own colours, at frozen anchors from rigs.json. Nothing below the nose moves sideways: the mouth is drawn
centred on its anchor x, and the jaw drop is a purely vertical warp of the chin region.

State per frame (all held / eased by the caller):
  mouth: one of X A B C D E F G H S (Rhubarb A-H + X rest + S smile), size (loudness, 0.8-1.2)
  lid:   upper-lid travel 0 (open) .. 1 (closed); -0.15 = wide; 5 blink steps are chosen by the caller
  gaze:  (gx, gy) in -1..1 (iris travel)
  brow:  raise (+ up, in picture px), tilt (+ inner ends up = worried), knit (+ inner ends down = cross)
  jaw:   vertical chin drop in picture px (follows the mouth shape)
"""
import math
import numpy as np, cv2, skia
from common import K, RIGS

def C(rgb, a=255): return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), a)
def fillp(c, a=255): return skia.Paint(Color=C(c, a), AntiAlias=True, Style=skia.Paint.kFill_Style)
def strokep(c, w, cap=skia.Paint.kRound_Cap): return skia.Paint(Color=C(c), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)

# ------------------------------------------------------------------ mouth chart
# u = upper opening height, d = lower opening height (x half-width), wf = width factor, rnd = roundness 0..1,
# tt = top-teeth band, tb = bottom-teeth band, tg = tongue, smile = corner lift, lip = lower-lip tuck (F/V)
MOUTHS = {
 "X": dict(wf=1.00, u=0.00, d=0.00, rnd=0.0, smile=0.10),
 "S": dict(wf=1.08, u=0.00, d=0.00, rnd=0.0, smile=0.28),
 "A": dict(wf=0.90, u=0.00, d=0.00, rnd=0.0, smile=0.02, press=True),
 "B": dict(wf=0.98, u=0.10, d=0.22, rnd=0.1, tt=0.16, tb=0.16, smile=0.10),
 "C": dict(wf=0.92, u=0.14, d=0.50, rnd=0.3, tt=0.16, tg=0.22, smile=0.04),
 "D": dict(wf=0.98, u=0.20, d=0.82, rnd=0.35, tt=0.17, tg=0.30, smile=0.02),
 "E": dict(wf=0.70, u=0.20, d=0.48, rnd=0.75, tt=0.12, tg=0.18, smile=0.0),
 "F": dict(wf=0.46, u=0.18, d=0.30, rnd=1.0, tg=0.0, smile=0.0),
 "G": dict(wf=0.88, u=0.12, d=0.10, rnd=0.1, tt=0.22, smile=0.04, fv=True),
 "H": dict(wf=0.90, u=0.14, d=0.46, rnd=0.3, tt=0.15, tg=0.30, tongue_up=True, smile=0.04),
}
JAW = {"X": 0, "S": 0, "A": 0, "B": 0.25, "C": 0.6, "D": 1.0, "E": 0.55, "F": 0.3, "G": 0.15, "H": 0.55}
SIZE = {"X": 0, "S": 0, "A": 0, "G": 1, "B": 1, "F": 1, "E": 2, "C": 2, "H": 2, "D": 3}

def _curve(x0, x1, y0, cy, rnd):
    """control points for a cubic from (x0,y0) to (x1,y0) bulging to depth cy"""
    k = 0.30 + 0.25 * rnd
    span = x1 - x0
    return (x0 + span * k * 0.6, y0 + cy * 1.33), (x1 - span * k * 0.6, y0 + cy * 1.33)

def mouth_paths(sh, hw, size=1.0):
    """opening path, upper-edge points, lower-edge points; mouth centre at (0,0), x right, y down"""
    m = MOUTHS[sh]; w = hw * m["wf"]; s = m.get("smile", 0) * hw
    u = m["u"] * hw * 2 * size; d = m["d"] * hw * 2 * size
    yc = -s * 0.5                                            # corners lifted, centre fixed
    p = skia.Path(); p.moveTo(-w, yc)
    a, b = _curve(-w, w, yc, -u, m["rnd"]); p.cubicTo(a[0], a[1] + s * 0.5, b[0], b[1] + s * 0.5, w, yc)
    a2, b2 = _curve(-w, w, yc, d, m["rnd"]); p.cubicTo(b2[0], b2[1] + s * 0.5, a2[0], a2[1] + s * 0.5, -w, yc); p.close()
    return p, w, yc, u, d

def draw_mouth(cv, r, sh, size=1.0):
    mo = r["mouth"]; col = r["col"]; hw = mo["hw"] * K
    cx, cy = mo["c"][0] * K, mo["c"][1] * K
    cv.save(); cv.translate(cx, cy); cv.rotate(mo.get("tilt", 0))
    m = MOUTHS[sh]; ink = col["ink"]; lw = max(2.0, 0.085 * hw)
    woman = mo["style"] == "woman"
    if m["u"] == 0 and m["d"] == 0:                           # closed shapes: a tapered line (+ lips for Mira)
        w = hw * m["wf"]; s = m.get("smile", 0) * hw
        press = m.get("press", False)
        if woman:
            ul = 0.20 * hw * (0.7 if press else 1.0); ll = 0.30 * hw * (0.75 if press else 1.0)
            up = skia.Path(); up.moveTo(-w, -s)
            up.cubicTo(-w * 0.55, -ul * 0.9, -w * 0.25, -ul * 1.25, 0, -ul * 0.85)        # cupid's bow
            up.cubicTo(w * 0.25, -ul * 1.25, w * 0.55, -ul * 0.9, w, -s)
            up.cubicTo(w * 0.5, s * 0.1, -w * 0.5, s * 0.1, -w, -s); up.close()
            cv.drawPath(up, fillp(col["lip2"]))
            lo = skia.Path(); lo.moveTo(-w, -s)
            lo.cubicTo(-w * 0.5, s * 0.1, w * 0.5, s * 0.1, w, -s)
            lo.cubicTo(w * 0.6, ll * 1.2, -w * 0.6, ll * 1.2, -w, -s); lo.close()
            cv.drawPath(lo, fillp(col["lip"]))
        ln = skia.Path(); ln.moveTo(-w, -s); ln.cubicTo(-w * 0.5, s * 0.15, w * 0.5, s * 0.15, w, -s)
        cv.drawPath(ln, strokep(ink, lw * (1.25 if press else 1.0)))
        if not woman:                                         # lower-lip hint: short stroke below the line
            lp = skia.Path(); lp.moveTo(-w * 0.32, 0.30 * hw); lp.cubicTo(-w * 0.1, 0.38 * hw, w * 0.1, 0.38 * hw, w * 0.32, 0.30 * hw)
            cv.drawPath(lp, strokep(col["shade"], lw * 0.8))
            for sx in (-1, 1):                                # corner ticks
                t = skia.Path(); t.moveTo(sx * w, -s); t.lineTo(sx * (w + 0.10 * hw), -s - 0.10 * hw)
                cv.drawPath(t, strokep(ink, lw * 0.7))
        else:
            lp = skia.Path(); lp.moveTo(-w * 0.22, 0.36 * hw * (0.8 if press else 1)); lp.lineTo(w * 0.22, 0.36 * hw * (0.8 if press else 1))
            cv.drawPath(lp, strokep(col["lip2"], lw * 0.7))
        cv.restore(); return
    path, w, yc, u, d = mouth_paths(sh, hw, size)
    if woman:                                                 # lips: constant bands around the opening
        ul = 0.17 * hw; ll = 0.27 * hw
        up = skia.Path(); up.moveTo(-w - 0.04 * hw, yc)
        a, b = _curve(-w, w, yc, -u, m["rnd"])
        up.cubicTo(a[0], a[1] - ul * 1.3, -w * 0.15, -u - ul * 1.25, 0, -u - ul * 0.85)
        up.cubicTo(w * 0.15, -u - ul * 1.25, b[0], b[1] - ul * 1.3, w + 0.04 * hw, yc)
        up.cubicTo(b[0], b[1], a[0], a[1], -w - 0.04 * hw, yc); up.close()
        cv.drawPath(up, fillp(col["lip2"]))
        lo = skia.Path(); lo.moveTo(-w - 0.04 * hw, yc)
        a2, b2 = _curve(-w, w, yc, d, m["rnd"])
        lo.cubicTo(a2[0], a2[1], b2[0], b2[1], w + 0.04 * hw, yc)
        lo.cubicTo(b2[0], b2[1] + ll * 1.3, a2[0], a2[1] + ll * 1.3, -w - 0.04 * hw, yc); lo.close()
        cv.drawPath(lo, fillp(col["lip"]))
    cv.drawPath(path, fillp(col["mouth"]))
    cv.save(); cv.clipPath(path, skia.ClipOp.kIntersect, True)
    top = -u - 2; bot = d + 2
    if m.get("tg", 0) > 0:
        tg = m["tg"] * hw * 2 * size
        if m.get("tongue_up"):
            cv.drawOval(skia.Rect(-w * 0.42, top + 0.1 * hw, w * 0.42, top + 0.1 * hw + tg * 1.6), fillp(col["tongue"]))
        else:
            cv.drawOval(skia.Rect(-w * 0.62, bot - tg, w * 0.62, bot + tg * 0.9), fillp(col["tongue"]))
    if m.get("tt", 0) > 0:
        th = m["tt"] * hw * 2
        tp = skia.Path(); tp.addRect(skia.Rect(-w, top - 4, w, top + th + 0.02 * hw * u / max(u, 1)))
        tpp = skia.Path(); tpp.moveTo(-w * 1.1, yc - 3)
        a, b = _curve(-w, w, yc, -u, m["rnd"])
        # band that follows the upper edge: upper edge shifted down by th
        tpp.moveTo(-w, yc); tpp.cubicTo(a[0], a[1], b[0], b[1], w, yc); tpp.lineTo(w, yc + th)
        tpp.cubicTo(b[0], b[1] + th, a[0], a[1] + th, -w, yc + th); tpp.close()
        cv.drawPath(tpp, fillp(col["teeth"]))
    if m.get("tb", 0) > 0:
        th = m["tb"] * hw * 2
        a2, b2 = _curve(-w, w, yc, d, m["rnd"])
        bp = skia.Path(); bp.moveTo(-w, yc); bp.cubicTo(a2[0], a2[1], b2[0], b2[1], w, yc); bp.lineTo(w, yc - th)
        bp.cubicTo(b2[0], b2[1] - th, a2[0], a2[1] - th, -w, yc - th); bp.close()
        cv.drawPath(bp, fillp(col["teeth"]))
    cv.restore()
    cv.drawPath(path, strokep(ink, lw))
    if m.get("fv"):                                           # F/V: lower lip tucked up under the top teeth
        a2, b2 = _curve(-w, w, yc, d, m["rnd"])
        lp = skia.Path(); lp.moveTo(-w * 0.85, yc + d * 0.5); lp.cubicTo(-w * 0.4, d + 0.22 * hw, w * 0.4, d + 0.22 * hw, w * 0.85, yc + d * 0.5)
        cv.drawPath(lp, strokep(col["lip"] if woman else col["shade"], lw * (2.6 if woman else 1.0)))
    elif not woman:
        lp = skia.Path(); yb = d + 0.22 * hw
        lp.moveTo(-w * 0.35, yb); lp.cubicTo(-w * 0.12, yb + 0.07 * hw, w * 0.12, yb + 0.07 * hw, w * 0.35, yb)
        cv.drawPath(lp, strokep(col["shade"], lw * 0.8))
    cv.restore()

# ------------------------------------------------------------------ eyes
def eye_geom(e):
    w = e["w"] * K / 2; up = e["up"] * K; lo = e["lo"] * K
    inner_right = e["inner"] == "right"
    return w, up, lo, inner_right

def eye_edges(e, lid):
    """returns (upper-lid edge path points fn, lower edge) as cubic control sets in eye-local coords"""
    w, up, lo, ir = eye_geom(e); pk = e.get("peak", 0) * w
    upper = [(-w, 0), (-w * 0.45 + pk, -up * 1.25), (w * 0.45 + pk, -up * 1.25), (w, 0)]
    lower = [(-w, 0), (-w * 0.4, lo * 1.3), (w * 0.4, lo * 1.3), (w, 0)]
    f = max(-0.2, min(1.0, lid))
    lidc = [(u[0] + (l[0] - u[0]) * f, u[1] + (l[1] - u[1]) * f) for u, l in zip(upper, lower)]
    return upper, lower, lidc

def draw_eye(cv, r, e, lid, gaze, liner):
    col = r["col"]; ink = col["ink"]
    cx, cy = e["c"][0] * K, e["c"][1] * K
    w, up, lo, ir = eye_geom(e)
    cv.save(); cv.translate(cx, cy); cv.rotate(e.get("tilt", 0))
    if not ir: cv.scale(-1, 1)                                # outer corner always at +x in local coords
    upper, lower, lidc = eye_edges(e, lid)
    lw = max(2.0, 0.11 * w)
    if lid >= 0.97:                                           # closed: one lash curve on the lower-lid line
        p = skia.Path(); p.moveTo(*lower[0]); p.cubicTo(lower[1][0], lower[1][1] * 0.55, lower[2][0], lower[2][1] * 0.55, *lower[3])
        cv.drawPath(p, strokep(ink, lw * 1.5))
        if liner == "wing": cv.drawPath(_wing(w, lower[3], lw), fillp(ink))
        if liner == "flick": cv.drawPath(_flick(w, lower[3], lw), fillp(ink))
        cv.restore(); return
    # visible white = between lid edge and lower edge
    vis = skia.Path(); vis.moveTo(*lidc[0]); vis.cubicTo(*lidc[1], *lidc[2], *lidc[3])
    vis.cubicTo(*lower[2], *lower[1], *lower[0]); vis.close()
    cv.drawPath(vis, fillp((252, 250, 246)))
    cv.save(); cv.clipPath(vis, skia.ClipOp.kIntersect, True)
    gx, gy = gaze; sgn = 1 if ir else -1
    ir_r = e["r"] * K
    ix = sgn * gx * w * 0.42 + w * 0.02; iy = gy * up * 0.35 - up * 0.08
    cv.drawCircle(ix, iy, ir_r, fillp(col["iris"]))
    cv.drawCircle(ix, iy, ir_r, strokep(ink, max(1.5, lw * 0.35)))
    cv.drawCircle(ix, iy, ir_r * 0.48, fillp((14, 10, 10)))
    cv.drawCircle(ix - sgn * ir_r * 0.0 + ir_r * 0.32, iy - ir_r * 0.36, ir_r * 0.24, fillp((255, 255, 255)))
    cv.restore()
    # lid line (thick, tapered toward the inner corner)
    p = skia.Path(); p.moveTo(*lidc[0]); p.cubicTo(*lidc[1], *lidc[2], *lidc[3])
    cv.drawPath(p, strokep(ink, lw * 1.6))
    if liner == "wing": cv.drawPath(_wing(w, lidc[3], lw), fillp(ink))
    if liner == "flick": cv.drawPath(_flick(w, lidc[3], lw), fillp(ink))
    # lower lid: thin line on the outer 60 %
    q = skia.Path(); q.moveTo(w, 0); q.cubicTo(w * 0.55, lo * 1.15, w * 0.0, lo * 1.15, -w * 0.25, lo * 0.85)
    cv.drawPath(q, strokep(ink, lw * 0.55))
    cv.restore()

def _wing(w, end, lw):
    x, y = end; p = skia.Path()
    p.moveTo(x - w * 0.25, y - lw * 0.9); p.lineTo(x + w * 0.38, y - w * 0.30); p.lineTo(x - w * 0.05, y + lw * 0.6); p.close(); return p
def _flick(w, end, lw):
    x, y = end; p = skia.Path()
    p.moveTo(x - w * 0.2, y - lw * 0.8); p.lineTo(x + w * 0.16, y - w * 0.05); p.lineTo(x - w * 0.1, y + lw * 0.5); p.close(); return p

# ------------------------------------------------------------------ brows
def brow_path(b, raise_, tilt, knit, inner_first=True):
    pts = [(x * K, y * K) for x, y in b["pts"]]
    th = [t * K for t in b["th"]]
    dy = [-(raise_ + tilt) * K, -raise_ * K * 0.85, -raise_ * K * 0.7 + tilt * K * 0.3]
    dy[0] += knit * K
    pts = [(x, y + d) for (x, y), d in zip(pts, dy)]
    top, bot = [], []
    for i, (x, y) in enumerate(pts):
        top.append((x, y - th[i] / 2)); bot.append((x, y + th[i] / 2))
    p = skia.Path(); p.moveTo(*top[0])
    p.quadTo(top[1][0], top[1][1] - th[1] * 0.3, *top[2])
    p.lineTo(pts[2][0] + (pts[2][0] - pts[1][0]) * 0.12, pts[2][1] + th[2] * 0.2)
    p.lineTo(*bot[2]); p.quadTo(bot[1][0], bot[1][1] - th[1] * 0.2, *bot[0]); p.close()
    if b.get("bushy"):                                         # three swept tufts on top, pointing outward
        out = 1 if pts[2][0] > pts[0][0] else -1
        for t, sz in ((0.25, 0.9), (0.55, 1.1), (0.85, 1.0)):
            x, y = _quad(top, t); L = th[1] * sz
            tp = skia.Path(); tp.moveTo(x - out * L * 0.55, y + L * 0.25)
            tp.quadTo(x - out * L * 0.1, y - L * 0.6, x + out * L * 0.75, y - L * 0.7)
            tp.quadTo(x + out * L * 0.2, y - L * 0.1, x + out * L * 0.45, y + L * 0.3); tp.close()
            p = skia.Op(p, tp, skia.PathOp.kUnion_PathOp)
        # outer end flares down and out
        x, y = pts[2]; L = th[1]
        tp = skia.Path(); tp.moveTo(x - out * L * 0.6, y - th[2] * 0.4); tp.quadTo(x + out * L * 0.5, y - L * 0.2, x + out * L * 0.9, y + L * 0.6)
        tp.quadTo(x + out * L * 0.1, y + L * 0.3, x - out * L * 0.6, y + th[2] * 0.5); tp.close()
        p = skia.Op(p, tp, skia.PathOp.kUnion_PathOp)
    return p
def _quad(pts, t):
    t = max(0, min(1, t)); a, b, c = pts
    return ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1])

def draw_brows(cv, r, raise_, tilt, knit, asym=0.0):
    col = r["col"]
    for i, b in enumerate(r["brows"]):
        p = brow_path(b, raise_ + (asym if i == 1 else 0), tilt, knit)
        cv.drawPath(p, fillp(col["brow"]))
        if b.get("bushy"): cv.drawPath(p, strokep(col["ink"], 2.2 * K / 2 * 1.2))

# ------------------------------------------------------------------ jaw (vertical only)
_JW = {}
def jaw_warp(img, r, drop, origin):
    """img: head-region RGBA uint8 whose top-left is at canvas coords origin. drop in picture px (>=0).
    y' = y - drop * w(y) * wx(x): pure vertical displacement, x is never touched."""
    if drop <= 0.01: return img
    h, w = img.shape[:2]; key = (id(r), h, w, origin)
    if key not in _JW:
        y0, yc, y1 = [v * K for v in r["mouth"]["jaw"]]; cx = r["mouth"]["c"][0] * K; hw = r["mouth"]["jaw_hw"] * K
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); yy += origin[1]; xx += origin[0]
        wy = np.where(yy < y0, 0, np.where(yy < yc, (yy - y0) / (yc - y0), np.clip(1 - (yy - yc) / (y1 - yc), 0, 1)))
        wy = 0.5 - 0.5 * np.cos(np.pi * wy)
        wx = np.clip(1 - np.abs(xx - cx) / hw, 0, 1); wx = 0.5 - 0.5 * np.cos(np.pi * wx)
        _JW[key] = ((wy * wx).astype(np.float32), (xx - origin[0]).astype(np.float32), (yy - origin[1]).astype(np.float32))
    wt, mx, my = _JW[key]
    return cv2.remap(img, mx, (my - float(drop) * K * wt).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# ------------------------------------------------------------------ whole head
def head_region(r):
    xs = [p[0] for p in r["head_poly"]]; ys = [p[1] for p in r["head_poly"]]
    return int(min(xs) * K), int(min(ys) * K), int(max(xs) * K), int(max(ys) * K)

_MU = {}
def moustache_layers(char, canvas_head, origin):
    """the Baron: split the moustache off the blank head; under it = flat skin (inpainted)"""
    if char in _MU: return _MU[char]
    r = RIGS[char]; img = canvas_head
    f = img[..., :3].astype(np.int16); sat = f.max(2) - f.min(2)
    x0, y0, x1, y1 = [v * K for v in (r["moustache"]["poly"][0][0], r["moustache"]["poly"][0][1], r["moustache"]["poly"][2][0], r["moustache"]["poly"][2][1])]
    reg = np.zeros(img.shape[:2], np.uint8); reg[y0 - origin[1]:y1 - origin[1], x0 - origin[0]:x1 - origin[0]] = 1
    white = ((f.min(2) > 205) & (sat < 40) & (img[..., 3] > 200)).astype(np.uint8) * reg
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    big = np.argmax(st[1:, 4]) + 1; mm = (lab == big).astype(np.uint8)
    mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    hole = cv2.dilate(mm, np.ones((2 * K + 5, 2 * K + 5), np.uint8))     # include the ink outline
    hole = cv2.morphologyEx(hole, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    mous = img.copy(); mous[..., 3] = (hole * img[..., 3].astype(np.float32)).astype(np.uint8)
    under = img.copy()
    # under the moustache: the face is flat skin; outside the face the bubble stays see-through
    face = np.zeros(img.shape[:2], np.uint8)
    poly = np.array([[(x * K - origin[0], y * K - origin[1]) for x, y in r["face_under"]]], np.int32)
    cv2.fillPoly(face, poly, 1)
    skin = np.array(r["col"]["skin"][::-1], np.uint8)[::-1]
    sel = (hole > 0) & (face > 0)
    under[sel, :3] = r["col"]["skin"]; under[sel, 3] = 255
    out = (hole > 0) & (face == 0); under[out, 3] = 0
    _MU[char] = (mous, under, hole); return _MU[char]

def lift_moustache(mous, r, lift, origin):
    if lift <= 0.01: return mous
    h, w = mous.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx = r["moustache"]["lift_c"] * K - origin[0]
    wx = np.clip(1 - np.abs(xx - cx) / (r['moustache'].get('lift_hw', 150) * K), 0, 1); wx = 0.5 - 0.5 * np.cos(np.pi * wx)
    return cv2.remap(mous, xx, (yy + float(lift) * K * wx).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))

def render_head(char, body, st, features=True):
    """body: full 2x RGBA uint8 pose canvas (modified copy returned). st: dict(mouth, size, lid, gaze, brow, jaw, lift).
    features=False draws no eyes/brows/mouth (used by the measurement)"""
    r = RIGS[char]; x0, y0, x1, y1 = head_region(r)
    out = body.copy(); head = out[y0:y1, x0:x1].copy()
    if char == "baron":
        mous, under, hole = moustache_layers(char, head, (x0, y0))
        head = under.copy()
        hole_a = head[..., 3:4].astype(np.float32) / 255
        base = out[y0:y1, x0:x1]
        # keep the see-through bubble outside the face
        head = np.where(hole[..., None] > 0, head, base)
    head = jaw_warp(head, r, st.get("jaw", 0.0), (x0, y0))
    surf = skia.Surface(np.ascontiguousarray(head), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    with surf as cv:
        cv.translate(-x0, -y0)
        if not features: cv.scale(0, 0)
        dy = st.get("jaw", 0.0) * K * 0.55
        cv.save(); cv.translate(0, 0)
        draw_mouth_jaw(cv, r, st["mouth"], st.get("size", 1.0), dy)
        cv.restore()
        for e in r["eyes"]: draw_eye(cv, r, e, st.get("lid", 0.0), st.get("gaze", (0, 0)), r.get("liner", "none"))
        b = st.get("brow", (0, 0, 0)); draw_brows(cv, r, *b)
    head = surf.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    if char == "baron":
        m = lift_moustache(mous, r, st.get("lift", 0.0), (x0, y0)).astype(np.float32)
        a = m[..., 3:4] / 255; hf = head.astype(np.float32)
        hf[..., :3] = hf[..., :3] * (1 - a) + m[..., :3] * a; hf[..., 3:] = np.maximum(hf[..., 3:], m[..., 3:])
        head = (hf + 0.5).astype(np.uint8)
    out[y0:y1, x0:x1] = head
    return out

def draw_mouth_jaw(cv, r, sh, size, dy):
    """the opening's top edge stays on the anchor; the lower half follows the chin drop (vertical only)"""
    draw_mouth(cv, r, sh, size)

def mouth_only(char, st):
    """the mouth drawing alone on a transparent head-region canvas (for the anchor measurement)"""
    r = RIGS[char]; x0, y0, x1, y1 = head_region(r)
    a = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    surf = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    with surf as cv:
        cv.translate(-x0, -y0); draw_mouth(cv, r, st["mouth"], st.get("size", 1.0))
    return surf.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType), (x0, y0)
