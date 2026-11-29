#!/usr/bin/env python3
"""SAMPLE 7: one continuous 35 s piece of E01 scene 3 (v5) on the recast stems, built on the face-test engine
(s6_facetest2: head-locked face, frozen mouth/eye alignment, base brows, vertical jaw) plus the finesse layer:
- mouths on ones: a flow-morphed in-between on the first frame of every change between two open shapes
- whole body alive: head and body as two layers; the body follows the head with lag, breathes, shifts weight;
  hair/braid ride the body layer (lag)
- gestures on ones: continuous eased position through the drawn in-betweens, flow-morphed between neighbours
- eyes/brows: blinks with a head dip, brow lift on stressed syllables (vertical warp of the base brows only)
- camera: eased push/drift per shot, parallax between character and set, cuts on movement
- temporal supersampling (3 sub-frames) while anything moves fast
usage: s7.py OUTDIR [--still T ...] [--frames a:b]"""
import json, math, os, sys, subprocess, time
import numpy as np, cv2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
_a = sys.argv[:]; sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s6_facetest2 as T
import s6_smooth as SM
from rig import ease, noise1
sys.argv = _a
B = T.B; W, H, FPS = T.W, T.H, T.FPS; S, CX = T.S, T.CX

def L(n, start, quiet=False):
    return T.line(f"E01v5_S03_L{n:02d}_{'JAX' if n in (2, 5, 7, 9, 11) else 'MIRA'}", start, quiet)
LN = {1: L(1, 1.0, True), 2: L(2, 3.75), 3: L(3, 5.25, True), 4: L(4, 6.9, True), 5: L(5, 10.75), 6: L(6, 12.85, True),
      7: L(7, 14.2), 8: L(8, 16.15, True), 9: L(9, 19.7), 10: L(10, 24.95, True), 11: L(11, 27.0)}
for k_, l_ in LN.items():
    l_["track"] = T.track(l_, "J" if k_ in (2, 5, 7, 9, 11) else "M")
    if k_ in (2, 5, 7, 9, 11): l_["track"] = ["X" if v in ("B", "G") else v for v in l_["track"]]
TAP_IN = ["MG_form", "MG3_tA0", "MG2_tA", "MG2_tB", "MG_tap"]
PLEA = ["J5_cu", "JG_h1", "JG_h2", "JG_h3", "JG_plea"]; P2 = ["JG_plea", "JG3_p05", "JG3_p1", "JG3_p15", "JG2_plea2"]
# shots: kind, who (k), t0, t1, lines spoken by this character in the shot, camera, eye plan, gestures
SHOTS = [
 dict(id="S1", kind="wide", k="M", t0=0.0, t1=3.2, lines=[1], eyes=[(0, "down")], blinks=[2.2], gest=[]),
 dict(id="S2", kind="track", k="J", t0=3.2, t1=9.6, lines=[2], eyes=[(3.2, "hright"), (3.55, "right"), (4.3, "hleft"), (4.38, "left"), (5.0, "hleft"), (5.08, "open")],
      blinks=[6.4], gest=[]),
 dict(id="S3", kind="ots", k="M", t0=9.6, t1=14.0, lines=[4, 6], eyes=[(9.6, "down"), (12.3, "hdown"), (12.38, "open")], blinks=[10.55], gest=[]),
 dict(id="S4", kind="cu", k="J", t0=14.0, t1=15.85, lines=[7], eyes=[(14.0, "open"), (14.12, "wider_h"), (14.2, "wider"), (14.95, "wider_h"), (15.03, "hleft"), (15.11, "left")], blinks=[], gest=[]),
 dict(id="S5", kind="cu", k="M", t0=15.85, t1=19.55, lines=[8], eyes=[(15.85, "open")], blinks=[18.6], gest=[("ARM", 15.85), (17.2, TAP_IN, 0.42), (17.75, TAP_IN[::-1], 0.5)]),
 dict(id="S6", kind="cu", k="J", t0=19.55, t1=24.8, lines=[9], eyes=[(19.55, "open")], blinks=[], gest=[(19.75, PLEA, 0.55), (22.75, P2, 0.4), (23.35, P2[::-1], 0.4), (24.0, PLEA[::-1], 0.6)]),
 dict(id="S7", kind="cu", k="M", t0=24.8, t1=26.85, lines=[10], eyes=[(24.8, "open")], blinks=[26.25], gest=[]),
 dict(id="S8", kind="cu", k="J", t0=26.85, t1=29.1, lines=[11], eyes=[(26.85, "open"), (26.95, "hdown"), (27.03, "down"), (27.9, "hdown"), (27.98, "open")], blinks=[], gest=[]),
 dict(id="S9", kind="cu", k="M", t0=29.1, t1=35.0, lines=[], eyes=[(29.1, "open"), (30.4, "e34"), (32.6, "hdown"), (32.68, "down")], blinks=[29.9, 33.6], gest=[], smile=(30.0, 31.6)),
]
DUR = 35.0
LINES = list(LN.values())
T.LINES[:] = LINES
WHO = {n: ("J" if n in (2, 5, 7, 9, 11) else "M") for n in LN}

# ---------------------------------------------------------------- per-character "sh" view for the face engine
def face_sh(k, t, shot):
    """the line this character is speaking now (any shot), eyes/blinks from the shot if it is this character's"""
    ln = None
    for n, l in LN.items():
        if WHO[n] == k and l["start"] - 0.1 <= t < l["start"] + l["dur"] + 0.1: ln = l
    if ln is None: ln = dict(start=-99, dur=0, track=["X"], env=np.zeros(1), cues=[])
    own = shot["k"] == k
    return dict(k=k, line=ln, t0=shot["t0"], t1=shot["t1"], eyes=shot["eyes"] if own else [(0, "open")],
                blinks=shot["blinks"] if own else [], gest=[], scale=330, x=0, y=0)

# ---------------------------------------------------------------- mouth in-betweens (flow morph of the mouth box)
MORPH = SM.FaceMorph()
CLOSED = {"X", "A"}
def mouth_box(k):
    l = B.LM[T.BASE[k]]; (cx, cy), mw = l["mouth_c"], l["mouth_w"]
    return (int(cx - 0.75 * mw), int(l["lip_top"][1] - 0.25 * mw), int(cx + 0.75 * mw), int(l["lip_bot"][1] + 0.75 * mw))
def face_canvas(k, t, shot, brow_lift=0.0):
    sh = face_sh(k, t, shot)
    img = B.pic(T.BASE[k]).copy()
    img = T.eye_patch(img, k, T.eye_state(sh, t))
    m = T.mouth(sh, t); mp = T.mouth(sh, t - 1 / FPS)
    jaw = T.jaw_at(sh, t)
    img = T.jaw_warp(img, k, jaw)
    cur = T.mouth_patch(img, k, m, jaw)
    if m != mp and not (m in CLOSED and mp in CLOSED) and m not in ("A",):
        prev = T.mouth_patch(img, k, mp, jaw)
        cur = MORPH(prev, cur, 0.5, mouth_box(k))                    # one travelling frame between the two shapes
    if abs(brow_lift) > 0.05: cur = brow_warp(cur, k, brow_lift)
    return cur
_BW = {}
def brow_warp(img, k, lift):
    if k not in _BW:
        l = B.LM[T.BASE[k]]; h, w = img.shape[:2]; m = np.zeros((h, w), np.float32)
        for b in ("brow_l", "brow_r"):
            x0, y0, x1, y1 = l[b]; cv2.ellipse(m, (int((x0 + x1) / 2), int((y0 + y1) / 2)), (int((x1 - x0) * 0.7), int((y1 - y0) * 1.6 + 8)), 0, 0, 360, 1.0, -1)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _BW[k] = (xx, yy, cv2.GaussianBlur(m, (0, 0), 8))
    xx, yy, m = _BW[k]
    return cv2.remap(img, xx, (yy + lift * m).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def stress(t, k):
    """0..1 accent on stressed syllables of this character's speech (loudness onsets), springy decay"""
    v = 0.0
    for n, l in LN.items():
        if WHO[n] != k: continue
        lt = t - l["start"]
        if -0.05 < lt < l["dur"] + 0.4:
            e = l["env"]
            for i in range(1, 24):
                tt = lt - i * 0.02
                if 0 < tt < l["dur"]:
                    a, b = e[min(len(e) - 1, int(tt * 48))], e[min(len(e) - 1, int((tt - 0.06) * 48))] if tt > 0.06 else 0
                    if a - b > 0.25: v = max(v, (a - b) * math.exp(-(lt - tt) * 4))
    return min(1.0, v)

# ---------------------------------------------------------------- gestures on ones
BSHAPE = {}
def to_base(out, Tm, k="M"):
    h, w = B.pic(T.BASE[k]).shape[:2]
    if np.allclose(Tm, [[1, 0, 0], [0, 1, 0]]) and out.shape[:2] == (h, w): return out
    return cv2.warpAffine(out, cv2.invertAffineTransform(Tm), (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def composite(k, face, p, t):
    base = T.BASE[k]
    if p == base: return face
    Tm = T.T(base, p); pim = B.pic(p).copy()
    fw = cv2.warpAffine(face, Tm, (pim.shape[1], pim.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    T.head_lock(pim, base, p, Tm); wb, hm = T._HM[(base, p)]
    return to_base(pim * (1 - hm) + fw * hm, Tm, k)
_GF = {}
def gesture_morph(A, Bm, f, key):
    """flow in-between of two neighbouring drawings (same face), limited to where they differ"""
    if f < 0.02: return A
    if f > 0.98: return Bm
    if key not in _GF:
        d = (np.abs(A - Bm).max(2) > 0.08).astype(np.uint8)
        ys, xs = np.nonzero(d)
        if len(ys) == 0: _GF[key] = None
        else:
            pad = 40; box = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(A.shape[1], xs.max() + pad), min(A.shape[0], ys.max() + pad))
            _GF[key] = box
    box = _GF[key]
    if box is None: return A
    return MORPH(A, Bm, f, box) if False else _flow_mix(A, Bm, f, box, key)
_FL = {}
def _flow_mix(A, Bm, f, box, key):
    x0, y0, x1, y1 = box
    if key not in _FL:
        g = lambda im: cv2.cvtColor((np.clip(im[y0:y1, x0:x1, :3], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        _FL[key] = (dis.calc(g(A), g(Bm), None), dis.calc(g(Bm), g(A), None))
    fab, fba = _FL[key]; h, w = y1 - y0, x1 - x0; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    Aw = cv2.remap(np.ascontiguousarray(A[y0:y1, x0:x1]), xx - f * fab[..., 0], yy - f * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Bw = cv2.remap(np.ascontiguousarray(Bm[y0:y1, x0:x1]), xx - (1 - f) * fba[..., 0], yy - (1 - f) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    mid = Aw * (1 - f) + Bw * f
    out = A.copy(); fe = np.ones((h, w), np.float32); fe[:6] = fe[-6:] = 0; fe[:, :6] = fe[:, -6:] = 0
    fe = cv2.GaussianBlur(fe, (0, 0), 4)[..., None]
    out[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - fe) * (1 - f) + Bm[y0:y1, x0:x1] * (1 - fe) * f + mid * fe
    return out
def gesture_pose(shot, t):
    """(drawing a, drawing b, fraction) for the shot's gestures; continuous eased position through the drawings"""
    cur = (T.BASE[shot["k"]], None, 0.0)
    for g in shot["gest"]:
        if g[0] == "ARM": continue
        at, seq, dur = g
        if t < at: break
        u = ease("io", min(1.0, (t - at) / dur)) * (len(seq) - 1)
        i = min(len(seq) - 2, int(u)); f = u - i
        a, b = seq[i], seq[i + 1]
        a = a if os.path.exists(f"{CX}/{a}.png") else T.BASE[shot["k"]]; b = b if os.path.exists(f"{CX}/{b}.png") else a
        cur = (a, b, f) if u < len(seq) - 1 else (seq[-1], None, 0.0)
    return cur
def character(shot, t, k=None):
    """finished character (base coordinates) at time t; head layer mask"""
    k = k or shot["k"]
    lift = -2.5 * float(stress(t, k)) if k == shot["k"] else 0.0
    face = face_canvas(k, t, shot, lift)
    arm = [g for g in shot["gest"] if g[0] == "ARM"]
    if arm and k == "M" and t < shot["gest"][1][0]:
        T.mira_arm_angle = lambda tt, t0=arm[0][1]: -80.0 * (1 - ease("io", min(1.0, max(0.0, (tt - t0 - 0.05) / 1.0))))
        out, Tm = T.baron_pose(t, face, None, "M"); return to_base(out, Tm, "M")
    a, b, f = gesture_pose(shot, t) if k == shot["k"] else (T.BASE[k], None, 0.0)
    # flow morphs between neighbouring hand drawings ghosted (two hands): show the nearer drawing instead;
    # the eased timing spreads the drawings so none is held less than 2 frames
    if b is not None and f >= 0.5: a = b
    return composite(k, face, a, t)

# ---------------------------------------------------------------- body alive: head and body layers
_HMASK = {}
def head_mask(k, shape):
    if k not in _HMASK:
        l = B.LM[T.BASE[k]]; ox = np.array([p[0] for p in l["oval"]]); oy = np.array([p[1] for p in l["oval"]])
        m = np.zeros(shape[:2], np.float32)
        cx, cy = ox.mean(), oy.mean(); rx, ry = (ox.max() - ox.min()) * 0.85, (oy.max() - oy.min()) * 0.85
        cv2.ellipse(m, (int(cx), int(cy - ry * 0.25)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
        neck = l["chin"][1] + 0.25 * (oy.max() - oy.min())
        m[int(neck):] = 0
        _HMASK[k] = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
    return _HMASK[k]
def env_k(t, k):
    for n, l in LN.items():
        if WHO[n] == k and l["start"] <= t < l["start"] + l["dur"]: return float(l["env"][min(len(l["env"]) - 1, int((t - l["start"]) * 48))])
    return 0.0
def head_tilt(t, k, seed):
    blink_dip = 0.0
    return 0.55 * math.sin(t * 2 * math.pi / 5.3 + seed) + SM.stress_nod(lambda tt: env_k(tt, k), t, 1.5)
def place_char(img, k, t, x, y, scale, seed, bob=0.0, sway=0.0):
    """head layer rotates about the neck; the body layer follows the head 0.15 s late at 40%, breathes and shifts"""
    base = T.BASE[k]; l = B.LM[base]; c, fh = B.face_geo(base); s = scale / fh
    neck = np.array([l["chin"][0], l["chin"][1] + 0.15 * fh])
    th = head_tilt(t, k, seed); tb = 0.4 * head_tilt(t - 0.15, k, seed) + 0.35 * math.sin(t * 2 * math.pi / 7.1 + seed * 2)
    nod = 1.4 * SM.stress_nod(lambda tt: env_k(tt, k), t, 1.0)
    breath = 0.006 * math.sin(t * 2 * math.pi / 3.6 + seed)
    def Mfor(rot, sy, extra_y):
        a = math.radians(rot); cs, sn = math.cos(a), math.sin(a)
        R = np.array([[cs * s, -sn * s * sy, 0], [sn * s, cs * s * sy, 0]], np.float64)
        R[:, 2] = np.array([x + sway, y + bob + extra_y]) - R[:, :2] @ np.array(c)
        return R
    # body: pivot round the waist (bottom of the picture) so the shoulders lean; breathing lifts the chest
    Mb = Mfor(tb, 1 + breath, 0.0)
    waist = np.array([c[0], img.shape[0]]); wpt = Mb @ np.array([waist[0], waist[1], 1.0])
    body = cv2.warpAffine(img, Mb, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    # head: rotate about the neck point of the BODY-placed picture
    npt = Mb @ np.array([neck[0], neck[1], 1.0])
    R = cv2.getRotationMatrix2D((float(npt[0]), float(npt[1])), -(th - tb), 1.0); R[1, 2] += nod
    Mh = (np.vstack([R, [0, 0, 1]]) @ np.vstack([Mb, [0, 0, 1]]))[:2]
    hm = head_mask(k, img.shape)
    head = cv2.warpAffine(img * hm, Mh, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    hmw = cv2.warpAffine(hm, Mh, (W, H), flags=cv2.INTER_LINEAR)[..., None] if hm.ndim == 3 else None
    return body * (1 - head[..., 3:4]) + head

# ---------------------------------------------------------------- backgrounds and shots
def hall_bg(t, cx, cy, z, blur):
    bg, fgw, fgi, M = B.set_bg("S5_wide2", t, (cx, cy, z))
    return (cv2.GaussianBlur(bg, (0, 0), blur) if blur else bg), fgw, fgi, M
MK = B.MARK["S5_wide2"]; KK = W / 1672
def drift(t, sd, a=6.0): return a * math.sin(t * 2 * math.pi / 9.0 + sd), 0.6 * a * math.sin(t * 2 * math.pi / 7.3 + sd * 1.7)
_BACK = {}
def back_piece(name):
    if name not in _BACK: _BACK[name] = B.pic(name)
    return _BACK[name]
def render(t):
    sh = [s for s in SHOTS if s["t0"] <= t < s["t1"]][-1]; u = ease("io", (t - sh["t0"]) / (sh["t1"] - sh["t0"]))
    dx, dy = drift(t, ord(sh["id"][1]))
    if sh["kind"] == "wide":
        cam = (980 + 60 * u, 545 - 10 * u, 1.0 + 0.06 * u)
        img, fgw, fgi, M = hall_bg(t, *cam, 0)
        mx, my = [v * KK for v in MK["mira_head"]]
        mira = character(sh, t, "M")
        p = M @ np.array([mx, 405 * KK, 1.0])           # she stands behind the counter: chin just above its top
        lay = place_char(mira, "M", t, float(p[0]), float(p[1]), MK["mira_face_h"] * KK * M[0, 0] * 1.35, 3)
        img = B.over(img, B.rim(lay, 0.4))
        return img * (1 - fgw) + fgi * fgw
    if sh["kind"] == "track":
        # Jax walks (chest-up): the hall slides behind him, step bob and sway on the walk rhythm; he slows and stops at the counter
        stop = 8.7; v = 1.0 if t < stop - 0.9 else max(0.0, (stop - t) / 0.9) ** 1.6
        def pos(tt):  # distance walked (integral of eased speed), set pixels
            if tt < stop - 0.9: return 260 * (tt - sh["t0"])
            q = min(0.9, tt - (stop - 0.9)); return 260 * (stop - 0.9 - sh["t0"]) + 260 * 0.9 * (1 - (1 - q / 0.9) ** 2.6) / 2.6
        cxp = 380 + pos(t) * 0.75
        img, _, _, _ = hall_bg(t, cxp, 470, 1.85, 2.2)
        ph = (t - sh["t0"]) * 2 * math.pi * 1.7
        bob = -10 * abs(math.sin(ph)) * v + 3 * (1 - v) * math.sin((t - stop) * 9) * math.exp(-max(0, t - stop) * 4) if t > stop else -10 * abs(math.sin(ph)) * v
        sway = 6 * math.sin(ph / 2) * v
        jax = character(sh, t, "J")
        lay = place_char(jax, "J", t, 760 + dx, 470 + dy, 330, 5, bob, sway)
        return B.over(img, B.rim(lay, 0.45, 4, (1, -1)))
    if sh["kind"] == "ots":
        img, _, _, _ = hall_bg(t, 320 * KK + 40 * u, 300 * KK, 2.0 + 0.08 * u, 3.0)
        mira = character(sh, t, "M")
        img = B.over(img, B.rim(place_char(mira, "M", t, 1220 + dx * 0.6, 500 + dy * 0.6, 270, 3), 0.45, 4, (1, -1)))
        bk = back_piece("J7_back"); bb = cv2.boundingRect((bk[..., 3] > 0.1).astype(np.uint8))
        sc = 1080 * 0.95 / max(1, bb[3]); sp = 0.003 * math.sin(t * 2 * math.pi / 3.6)
        Mbk = np.float64([[sc, 0, -bb[0] * sc - 80 + dx * 1.3 + 4 * math.sin(t * 1.3)], [0, sc * (1 + sp), H - (bb[1] + bb[3]) * sc + 40 + dy * 1.3]])
        fg = cv2.warpAffine(bk, Mbk, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        fg = cv2.GaussianBlur(fg, (0, 0), 5)
        return B.over(img, fg)
    # close-ups: warm hall behind, slow push-in, parallax (set moves at half the character's drift)
    k = sh["k"]; z = 1.0 + 0.045 * u
    bx, by = ((300, 300) if k == "M" else tuple(MK["cu_bg_jax"]))        # reverse angle: Mira against the warm lantern wall
    img, _, _, _ = hall_bg(t, bx * KK - 30 * u + dx * 0.5, by * KK + dy * 0.5, 2.2 * z, 3.0)
    ch = character(sh, t, k)
    x, y = (1160, 470) if k == "M" else (760, 470)
    if sh.get("smile"):
        a0, a1 = sh["smile"]; sm = ease("io", (t - a0) / 0.35) - ease("io", (t - (a1 - 0.35)) / 0.35) if a0 <= t <= a1 else 0.0
        ch = corner_lift(ch, k, 4.0 * max(0, sm))
    lay = place_char(ch, k, t, x + dx, y + dy, 330 * z, 3 if k == "M" else 5)
    return B.over(img, B.rim(lay, 0.45, 4, (1, -1)))
_CL = {}
def corner_lift(img, k, amt):
    """the almost-smile: mouth corners pulled up a few pixels (vertical-only warp of the base lips)"""
    if amt < 0.05: return img
    if k not in _CL:
        l = B.LM[T.BASE[k]]; h, w = img.shape[:2]; m = np.zeros((h, w), np.float32)
        for q in (l["mouth_l"], l["mouth_r"]): cv2.circle(m, (int(q[0]), int(q[1])), int(0.18 * l["mouth_w"]), 1.0, -1)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _CL[k] = (xx, yy, cv2.GaussianBlur(m, (0, 0), 0.12 * l["mouth_w"]))
    xx, yy, m = _CL[k]
    return cv2.remap(img, xx, (yy + amt * m).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# ---------------------------------------------------------------- frame: motion blur, finish, subtitles
def moving(t):
    sh = [s for s in SHOTS if s["t0"] <= t < s["t1"]][-1]
    if sh["kind"] == "track": return True
    for g in sh["gest"]:   # only continuous moves are blurred; drawing swaps would blur into double hands
        if g[0] == "ARM" and g[1] - 0.05 <= t <= g[1] + 1.15: return True
    return False
import skia
from rig import col, P
def frame(t):
    if moving(t):
        subs = [t - 1 / 120, t, t + 1 / 120]
        sh = [s for s in SHOTS if s["t0"] <= t < s["t1"]][-1]
        subs = [min(max(x, sh["t0"]), sh["t1"] - 1e-3) for x in subs]
        img = sum(render(x) for x in subs) / 3.0
    else: img = render(t)
    o = B.finish(img, t)
    for l in LINES:
        if l["start"] - 0.05 <= t < l["start"] + l["dur"] + 0.25:
            sf_ = skia.Surface(W, H); cv = sf_.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
            fnt = skia.Font(skia.Typeface("DejaVu Sans"), 30); tw = fnt.measureText(l["text"])
            cv.drawString(l["text"], (W - tw) / 2, H - 36, fnt, P(col("#000000", 220), 6)); cv.drawString(l["text"], (W - tw) / 2, H - 36, fnt, P(col("#ffffff")))
            aa = sf_.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al = aa[..., 3:4] / 255
            o = (o * (1 - al) + aa[..., :3] * al).astype(np.uint8)
    if t < 0.5: o = (o * (t / 0.5)).astype(np.uint8)
    if DUR - t < 0.6: o = (o * max(0, (DUR - t) / 0.6)).astype(np.uint8)
    return o
def chunk(args):
    a, b, fn = args; cv2.setNumThreads(1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-threads", "1", fn], stdin=subprocess.PIPE)
    c0 = time.process_time()
    for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return time.process_time() - c0
def write_meta():
    import soundfile as sf
    R = "/home/user/Universe-Series"
    SR = 48000; mix = np.zeros((int(DUR * SR), 2))
    for l in LINES:
        a, sr = sf.read(l["src"], always_2d=True)
        if a.shape[1] == 1: a = np.repeat(a, 2, 1)
        s0 = int(l["start"] * SR); mix[s0:s0 + len(a)] += a[:len(mix) - s0]
    import pyloudnorm as pl
    mix *= 10 ** ((-16 - pl.Meter(SR).integrated_loudness(mix)) / 20); mix = np.clip(mix, -0.89, 0.89)
    sf.write(f"{OUT}/dialogue.wav", mix.astype(np.float32), SR)
    gest = []
    for s in SHOTS:
        for g in s["gest"]:
            gest.append({"shot": s["id"], "at_s": g[1] if g[0] == "ARM" else g[0], "what": "Mira lifts the form" if g[0] == "ARM" else ("Mira taps the form" if "MG" in g[1][0] or "MG" in g[1][-1] else "Jax open-palm plea"), "dur_s": 1.1 if g[0] == "ARM" else g[2]})
    json.dump({"name": "E01-sample7", "episode": "E01", "mix_version": 3, "duration_s": DUR,
               "note": "SAMPLE 7: continuous E01 scene 3 opening (v5 script, recast stems). Built by production/tools/toon/s7.py.",
               "dialogue": [{"id": l["id"], "start_s": l["start"], "dur": round(l["dur"], 3), "text": l["text"], "src": l["src"]} for l in LINES],
               "shots": [{"id": s["id"], "kind": s["kind"], "who": s["k"], "start_s": s["t0"], "end_s": s["t1"]} for s in SHOTS],
               "cuts_s": [s["t0"] for s in SHOTS[1:]], "gesture_beats": gest,
               "buttons": [{"what": "Mira's almost-smile", "at_s": 30.0}, {"what": "Jax stops at the counter", "at_s": 8.7}],
               "loudness": {"integrated": -16.0, "true_peak_ceiling": -2.0}}, open(f"{R}/episodes/E01/sample7-shotlist.json", "w"), indent=1)
if __name__ == "__main__":
    args = sys.argv[2:]
    if "--still" in args:
        for tt in args[args.index("--still") + 1:]:
            cv2.imwrite(f"{OUT}/still_{float(tt):06.2f}.png", cv2.cvtColor(frame(float(tt)), cv2.COLOR_RGB2BGR))
        sys.exit(0)
    nf = int(DUR * FPS); a0, b0 = 0, nf
    if "--frames" in args: a0, b0 = map(int, args[args.index("--frames") + 1].split(":"))
    n = 16; sz = math.ceil((b0 - a0) / n)
    jobs = [(a0 + i * sz, min(b0, a0 + (i + 1) * sz), f"{OUT}/seg_{i:02d}.mp4") for i in range(n) if a0 + i * sz < b0]
    import multiprocessing as mpc
    w0 = time.time()
    with mpc.get_context("spawn").Pool(4) as pool: cpu = pool.map(chunk, jobs)
    open(f"{OUT}/segs.txt", "w").write("".join(f"file '{os.path.basename(j[2])}'\n" for j in jobs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/segs.txt", "-c", "copy", f"{OUT}/picture.mp4"], check=True)
    write_meta()
    json.dump({"wall_s": round(time.time() - w0, 1), "cpu_s": round(sum(cpu), 1), "cpu_s_per_video_s": round(sum(cpu) / ((b0 - a0) / FPS), 1)}, open(f"{OUT}/render.json", "w"))
    print("done")
