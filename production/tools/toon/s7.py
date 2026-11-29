#!/usr/bin/env python3
"""SAMPLE 7 (v2): one continuous 37.5 s piece of E01 scene 3 (v5) on the recast stems.
Face engine = s6_facetest2 (head-locked face, frozen mouth/eye alignment, base brows, vertical jaw).
Finesse layer:
- GESTURES ON ONES from rigid painted pieces cut from the character's own drawings (s7_pieces.py): the piece
  enters from inside the body (below frame) and moves every frame on eased channels with overshoot/settle;
  4-sample motion blur (180-degree shutter) on every frame
- WALK-UP: knee-up pass, both arms rigid pieces swinging about the shoulder, legs shear-warped, body bob
- MOUTHS: chart shapes only (no blended frames); far-apart jumps pass through a drawn middle shape
- BODY ALIVE: three layers per character - body (breathing, lagging lean, weight shift on long lines, shoulder
  rise on the in-breath before a line), hair (head motion with spring lag and overshoot), face; Mira's earrings
  swing as pendulums
- EYES: 6-frame blinks with a head dip and brow settle; saccades through a halfway drawing; listener reacts
  (brows/lids) to the other character's stresses; eyes on the other character
- CUTS ON MOVEMENT: every shot opens with a settle move and ends on the start of a move
usage: s7.py OUTDIR [--still T ...] [--frames a:b]"""
import json, math, os, sys, subprocess, time
import numpy as np, cv2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
_a = sys.argv[:]; sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s6_facetest2 as T
import s6_smooth as SM
from rig import ease, noise1, Channels
sys.argv = _a
B = T.B; W, H, FPS = T.W, T.H, T.FPS; S, CX = T.S, T.CX
PC = json.load(open(f"{S}/s5/pieces/pieces.json"))
JAXN = (2, 5, 7, 9, 11)
def L(n, start, quiet=False):
    return T.line(f"E01v5_S03_L{n:02d}_{'JAX' if n in JAXN else 'MIRA'}", start, quiet)
LN = {1: L(1, 1.6, True), 2: L(2, 6.25), 3: L(3, 7.7, True), 4: L(4, 9.35, True), 5: L(5, 13.15), 6: L(6, 15.2, True),
      7: L(7, 16.45), 8: L(8, 18.55, True), 9: L(9, 22.05), 10: L(10, 27.4, True), 11: L(11, 29.4)}
for k_, l_ in LN.items():
    l_["track"] = T.track(l_, "J" if k_ in JAXN else "M")
    if k_ in JAXN: l_["track"] = ["X" if v in ("B", "G") else v for v in l_["track"]]
WHO = {n: ("J" if n in JAXN else "M") for n in LN}
LINES = list(LN.values()); T.LINES[:] = LINES
# piece channels: q = 1 out of shot (down inside the body) .. 0 in the drawn pose; rot = degrees about the pivot
SHOTS = [
 dict(id="S1", kind="wide", k="M", t0=0.0, t1=3.4, eyes=[(0, "down"), (2.35, "Dhalf"), (2.45, "hleft"), (2.53, "open")], blinks=[1.05],
      pieces={"form_A": dict(pivot=(430, 1000), dir=(0, 1), keys={"q": [[0, 1], [0.75, 0.45, "io", 0.55], [1.25, 0.62, "io", 0.3], [1.55, 0.5, "io", 0.3], [2.4, 1.0, "io", 0.55]]})}),
 dict(id="S2a", kind="walk", k="J", t0=3.4, t1=6.0, eyes=[(0, "open")], blinks=[], pieces={}),
 dict(id="S2b", kind="track", k="J", t0=6.0, t1=11.4, eyes=[(6.0, "hright"), (6.08, "right"), (6.7, "hright"), (6.78, "open"), (6.95, "hleft"), (7.03, "left"), (7.7, "hleft"), (7.78, "open")],
      blinks=[8.5, 10.2], pieces={}),
 dict(id="S3", kind="ots", k="M", t0=11.4, t1=16.2, eyes=[(11.4, "down"), (12.9, "Dhalf"), (12.98, "hdown"), (13.06, "open")], blinks=[12.55, 14.95], pieces={}),
 dict(id="S4", kind="cu", k="J", t0=16.2, t1=18.1, eyes=[(16.2, "open"), (16.32, "wider_h"), (16.4, "wider"), (17.2, "wider_h"), (17.28, "hleft"), (17.36, "left")], blinks=[], pieces={}),
 dict(id="S5", kind="cu", k="M", t0=18.1, t1=21.9, eyes=[(18.1, "open")], blinks=[21.05],
      pieces={"form_A": dict(pivot=(430, 1000), dir=(0, 1), keys={"q": [[18.1, 1], [19.2, -0.04, "io", 1.1], [19.45, 0, "io", 0.25]], "rot": [[0, 0]]}),
              "tap_A": dict(pivot=(900, 980), dir=(0.55, 1), keys={"q": [[19.2, 1], [20.0, -0.04, "io", 0.8], [20.2, 0, "io", 0.2], [20.9, 0], [21.75, 1, "io", 0.85]],
                                                                   "rot": [[20.0, 0], [20.2, 2.6, "io", 0.2], [20.38, -0.3, "io", 0.18], [20.6, 2.6, "io", 0.22], [20.8, -0.3, "io", 0.2], [20.9, 0, "io", 0.1]]})}),
 dict(id="S6", kind="cu", k="J", t0=21.9, t1=27.2, eyes=[(21.9, "open")], blinks=[], pieces={
      "plea_L": dict(pivot=(650, 1010), dir=(-0.2, 1), lift=-90, keys={"q": [[22.1, 1], [22.95, -0.04, "io", 0.85], [23.2, 0, "io", 0.25], [26.3, 0], [27.15, 1, "io", 0.85]],
                                                          "rot": [[24.9, 0], [25.35, -7.6, "io", 0.45], [25.5, -7, "io", 0.15], [26.0, 0, "io", 0.5]]}),
      "plea_R": dict(pivot=(1250, 1010), dir=(0.2, 1), lift=-90, keys={"q": [[22.18, 1], [23.03, -0.04, "io", 0.85], [23.28, 0, "io", 0.25], [26.33, 0], [27.18, 1, "io", 0.85]],
                                                          "rot": [[24.98, 0], [25.43, 7.6, "io", 0.45], [25.58, 7, "io", 0.15], [26.08, 0, "io", 0.5]]})}),
 dict(id="S7", kind="cu", k="M", t0=27.2, t1=29.2, eyes=[(27.2, "open")], blinks=[28.85], pieces={}),
 dict(id="S8", kind="cu", k="J", t0=29.2, t1=31.5, eyes=[(29.2, "open"), (29.3, "hdown"), (29.38, "down"), (30.3, "hdown"), (30.38, "open")], blinks=[], pieces={},
      lean=[[29.2, 0], [29.6, 1, "back", 0.4], [31.2, 1], [31.5, 0.7, "io", 0.3]]),
 dict(id="S9", kind="cu", k="M", t0=31.5, t1=37.5, eyes=[(31.5, "open"), (32.6, "e34"), (35.0, "Dhalf"), (35.08, "down")], blinks=[32.2, 36.0], pieces={}, smile=(32.4, 34.2)),
]
DUR = 37.5
def shot_at(t): return [s for s in SHOTS if s["t0"] <= t < s["t1"]][-1]

# ---------------------------------------------------------------- speech helpers
def cur_line(k, t, pad=0.1):
    for n, l in LN.items():
        if WHO[n] == k and l["start"] - pad <= t < l["start"] + l["dur"] + pad: return l
    return None
def env_k(t, k):
    l = cur_line(k, t, 0.0)
    return float(l["env"][min(len(l["env"]) - 1, int((t - l["start"]) * 48))]) if l else 0.0
def stress(t, k):
    v = 0.0
    for n, l in LN.items():
        if WHO[n] != k: continue
        lt = t - l["start"]
        if -0.05 < lt < l["dur"] + 0.5:
            e = l["env"]
            for i in range(1, 25):
                tt = lt - i * 0.02
                if 0.06 < tt < l["dur"]:
                    a, b = e[min(len(e) - 1, int(tt * 48))], e[min(len(e) - 1, int((tt - 0.06) * 48))]
                    if a - b > 0.25: v = max(v, (a - b) * math.exp(-(lt - tt) * 4))
    return min(1.0, v)
def pre_breath(t, k):
    """0..1: the in-breath before each of this character's lines (shoulders rise), released over the line start"""
    v = 0.0
    for n, l in LN.items():
        if WHO[n] != k: continue
        d = l["start"] - t
        if 0 <= d < 0.45: v = max(v, ease("io", 1 - d / 0.45))
        elif -0.4 < d < 0: v = max(v, 1 - ease("io", -d / 0.4))
    return v
def weight_shift(t, k):
    """slow sideways weight shift during lines longer than 3 s"""
    for n, l in LN.items():
        if WHO[n] == k and l["dur"] > 3.0 and l["start"] <= t < l["start"] + l["dur"] + 0.5:
            return 14 * math.sin((t - l["start"]) / l["dur"] * math.pi)
    return 0.0

# ---------------------------------------------------------------- eyes
BLINK6 = {"open": ["e34", "half", "closed", "closed", "half", "e34"], "left": ["L34", "Lhalf", "closed", "closed", "Lhalf", "L34"],
          "down": ["Dhalf", "Dhalf", "closed", "closed", "Dhalf", "Dhalf"], "e34": ["half", "half", "closed", "closed", "half", "half"]}
def blink_frame(sh, t):
    for bt in sh["blinks"]:
        f = int(round((t - bt) * FPS))
        if 0 <= f < 6 and bt + 0.26 <= sh["t1"] - 0.2: return f
    return -1
def eye_state(sh, t):
    st = sh["eyes"][0][1]
    for at, s in sh["eyes"]:
        if t >= at: st = s
    f = blink_frame(sh, t)
    if f >= 0: return BLINK6.get(st, BLINK6["open"])[f]
    return st

# ---------------------------------------------------------------- face canvas
def face_canvas(k, t, sh):
    ln = cur_line(k, t) or dict(start=-99, dur=0, track=["X"], env=np.zeros(1), cues=[])
    fsh = dict(k=k, line=ln)
    img = B.pic(T.BASE[k]).copy()
    own = sh["k"] == k
    img = T.eye_patch(img, k, eye_state(sh, t) if own else "open")
    m = T.mouth(fsh, t)
    jaw = T.jaw_at(fsh, t)
    img = T.jaw_warp(img, k, jaw)
    img = T.mouth_patch(img, k, m, jaw)
    # brows: lift on own stresses, small reaction to the other's stresses (listening), settle down on a blink
    other = "J" if k == "M" else "M"
    lift = -2.6 * stress(t, k) - 1.6 * stress(t - 0.25, other)
    f = blink_frame(sh, t) if own else -1
    if f >= 0: lift += [0.5, 1.0, 1.5, 1.5, 1.0, 0.5][f]
    if abs(lift) > 0.05: img = brow_warp(img, k, lift)
    return img
_BW = {}
def brow_warp(img, k, lift):
    if k not in _BW:
        l = B.LM[T.BASE[k]]; h, w = img.shape[:2]; m = np.zeros((h, w), np.float32)
        for b in ("brow_l", "brow_r"):
            x0, y0, x1, y1 = l[b]; cv2.ellipse(m, (int((x0 + x1) / 2), int((y0 + y1) / 2)), (int((x1 - x0) * 0.7), int((y1 - y0) * 1.6 + 8)), 0, 0, 360, 1.0, -1)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _BW[k] = (xx, yy, cv2.GaussianBlur(m, (0, 0), 8))
    xx, yy, m = _BW[k]
    return cv2.remap(img, xx, (yy + lift * m).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
_CL = {}
def corner_lift(img, k, amt):
    if amt < 0.05: return img
    if k not in _CL:
        l = B.LM[T.BASE[k]]; h, w = img.shape[:2]; m = np.zeros((h, w), np.float32)
        for q in (l["mouth_l"], l["mouth_r"]): cv2.circle(m, (int(q[0]), int(q[1])), int(0.18 * l["mouth_w"]), 1.0, -1)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _CL[k] = (xx, yy, cv2.GaussianBlur(m, (0, 0), 0.12 * l["mouth_w"]))
    xx, yy, m = _CL[k]
    return cv2.remap(img, xx, (yy + amt * m).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# ---------------------------------------------------------------- earrings (Mira): pendulums on her ear lobes
_ER = {}
def earrings(img, k, swing):
    if k != "M" or abs(swing) < 0.2: return img
    if "M" not in _ER:
        b = B.pic(T.BASE["M"]); l = B.LM[T.BASE["M"]]; f = b[..., :3]
        gold = (f[..., 0] > 0.62) & (f[..., 1] > 0.42) & (f[..., 2] < 0.32) & (f[..., 0] - f[..., 2] > 0.4)
        ox = [p[0] for p in l["oval"]]; oy = [p[1] for p in l["oval"]]
        roi = np.zeros(gold.shape, bool); roi[int(l["nose"][1] - 40):int(l["chin"][1] + 10), int(min(ox) - 60):int(max(ox) + 60)] = True
        g = (gold & roi).astype(np.uint8)
        g = cv2.dilate(g, np.ones((5, 5), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(g, 8)
        items = []
        for i in range(1, n):
            if 60 < st[i, 4] < 3000:
                x, y, w, h = st[i, :4]; items.append((x, y, w, h))
        _ER["M"] = items
    out = img
    for (x, y, w, h) in _ER["M"]:
        pad = 8; x0, y0, x1, y1 = x - pad, y - 2, x + w + pad, y + h + pad
        sub = np.ascontiguousarray(out[y0:y1, x0:x1])
        R = cv2.getRotationMatrix2D((float(x + w / 2 - x0), 2.0), swing, 1.0)
        rot = cv2.warpAffine(sub, R, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        m = np.zeros(sub.shape[:2], np.float32); cv2.rectangle(m, (pad, 2), (pad + w, 2 + h), 1.0, -1)
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 2)[..., None]
        out = out.copy(); out[y0:y1, x0:x1] = sub * (1 - m) + rot * m
    return out

# ---------------------------------------------------------------- rigid pieces
_PI = {}
def piece_img(name):
    if name not in _PI:
        a = cv2.imread(f"{S}/s5/pieces/{name}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
        rgb = a[..., [2, 1, 0]] * a[..., 3:4]; _PI[name] = np.dstack([rgb, a[..., 3]])
    return _PI[name]
def piece_layer(name, spec, t, shape):
    ch = Channels(spec["keys"], {"q": 0.0, "rot": 0.0})
    q, rot = ch("q", t), ch("rot", t)
    if q > 0.995: return None   # q < 0 = a little past the drawn pose (overshoot), then settles
    dx, dy = spec["dir"]; dist = 620.0 * q
    px, py = spec["pivot"]
    R = cv2.getRotationMatrix2D((float(px), float(py)), -(rot + 22.0 * q * (1 if dx >= 0 else -1)), 1.0)
    R[0, 2] += dx * dist; R[1, 2] += dy * dist + spec.get("lift", 0.0)
    return cv2.warpAffine(piece_img(name), R, (shape[1], shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def character(sh, t, k=None):
    k = k or sh["k"]
    img = face_canvas(k, t, sh)
    for name, spec in (sh["pieces"].items() if k == sh["k"] else []):
        lay = piece_layer(name, spec, t, img.shape)
        if lay is not None:
            img = img * (1 - lay[..., 3:4]) + lay
    if sh.get("smile") and k == sh["k"]:
        a0, a1 = sh["smile"]
        sm = (ease("io", (t - a0) / 0.35) - ease("io", (t - (a1 - 0.35)) / 0.35)) if a0 <= t <= a1 else 0.0
        img = corner_lift(img, k, 4.0 * max(0.0, sm))
    return img

# ---------------------------------------------------------------- layers: body / hair / face
_HM = {}
def masks(k, shape):
    if k not in _HM:
        l = B.LM[T.BASE[k]]; ox = np.array([p[0] for p in l["oval"]]); oy = np.array([p[1] for p in l["oval"]])
        head = np.zeros(shape[:2], np.float32)
        cx, cy = ox.mean(), oy.mean(); rx, ry = (ox.max() - ox.min()) * 0.85, (oy.max() - oy.min()) * 0.85
        cv2.ellipse(head, (int(cx), int(cy - ry * 0.25)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
        head[int(l["chin"][1] + 0.25 * (oy.max() - oy.min())):] = 0
        head = cv2.GaussianBlur(head, (0, 0), 12)
        face = np.zeros(shape[:2], np.float32); cv2.fillPoly(face, [np.array(l["oval"], np.int32)], 1.0)
        face = cv2.GaussianBlur(cv2.dilate(face, np.ones((25, 25), np.uint8)), (0, 0), 8)
        hair = np.clip(head - face, 0, 1)
        _HM[k] = (np.minimum(head, face)[..., None], hair[..., None])
    return _HM[k]
def tilt_fn(k, seed):
    return lambda tt: 0.55 * math.sin(tt * 2 * math.pi / 5.3 + seed) + SM.stress_nod(lambda x: env_k(x, k), tt, 1.5)
def place_char(img, k, t, x, y, scale, seed, sh, bob=0.0, sway=0.0, lean=0.0, extra_tilt=0.0):
    base = T.BASE[k]; l = B.LM[base]; c, fh = B.face_geo(base); s = scale / fh
    neck = np.array([l["chin"][0], l["chin"][1] + 0.15 * fh])
    tf = tilt_fn(k, seed)
    th = tf(t) + extra_tilt
    tb = 0.4 * tf(t - 0.15) + 0.35 * math.sin(t * 2 * math.pi / 7.1 + seed * 2) + lean + 0.4 * extra_tilt
    nod = 1.4 * SM.stress_nod(lambda x: env_k(x, k), t, 1.0)
    bf = blink_frame(sh, t) if sh["k"] == k else -1
    if bf >= 0: nod += [0.8, 1.6, 2.2, 2.2, 1.6, 0.8][bf]                    # slight head dip with each blink
    breath = 0.006 * math.sin(t * 2 * math.pi / 3.6 + seed)
    shoulder = -6.0 * pre_breath(t, k)                                         # in-breath before a line
    ws = weight_shift(t, k)
    def Mfor(rot, sy, ex, ey):
        a = math.radians(rot); cs, sn = math.cos(a), math.sin(a)
        R = np.array([[cs * s, -sn * s * sy, 0], [sn * s, cs * s * sy, 0]], np.float64)
        R[:, 2] = np.array([x + sway + ex, y + bob + ey]) - R[:, :2] @ np.array(c)
        return R
    Mb = Mfor(tb, 1 + breath, ws, shoulder * 0.5)
    body = cv2.warpAffine(img, Mb, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    npt = Mb @ np.array([neck[0], neck[1], 1.0])
    def Mh_at(tt, over=1.0):
        thh = tf(tt) + extra_tilt; tbb = 0.4 * tf(tt - 0.15) + 0.35 * math.sin(tt * 2 * math.pi / 7.1 + seed * 2) + lean + 0.4 * extra_tilt
        R = cv2.getRotationMatrix2D((float(npt[0]), float(npt[1])), -(thh - tbb) * over, 1.0); R[1, 2] += nod + shoulder * 0.3
        return (np.vstack([R, [0, 0, 1]]) @ np.vstack([Mb, [0, 0, 1]]))[:2]
    Mh = Mh_at(t)
    # hair: the head's motion 0.1 s late with 20% overshoot (spring lag)
    th_now, th_lag = tf(t), tf(t - 0.1)
    Mhair = Mh_at(t - 0.1, 1.2) if abs(th_now - th_lag) > 1e-3 else Mh
    fm, hm = masks(k, img.shape)
    sw = 9.0 * (tf(t - 0.12) - tf(t)) + 3.0 * math.sin(t * 2 * math.pi / 2.3)    # earring swing
    face_src = earrings(img, k, sw) if k == "M" else img
    hair = cv2.warpAffine(img * hm, Mhair, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    face = cv2.warpAffine(face_src * fm, Mh, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    out = body * (1 - hair[..., 3:4]) + hair
    return out * (1 - face[..., 3:4]) + face

# ---------------------------------------------------------------- shots
MK = B.MARK["S5_wide2"]; KK = W / 1672
def hall_bg(t, cx, cy, z, blur):
    bg, fgw, fgi, M = B.set_bg("S5_wide2", t, (cx, cy, z))
    return (cv2.GaussianBlur(bg, (0, 0), blur) if blur else bg), fgw, fgi, M
def drift(t, sd, a=6.0): return a * math.sin(t * 2 * math.pi / 9.0 + sd), 0.6 * a * math.sin(t * 2 * math.pi / 7.3 + sd * 1.7)
def cut_motion(sh, t, i):
    """entry settle (motion carried across the cut) and the start of a move into the next cut"""
    sgn = 1 if i % 2 else -1
    e = 1.6 * sgn * (1 - ease("io", (t - sh["t0"]) / 0.45))
    x = 14 * sgn * (1 - ease("io", (t - sh["t0"]) / 0.45))
    d = sh["t1"] - t
    if d < 0.3: e += -0.9 * sgn * ease("in", 1 - d / 0.3); x += -8 * sgn * ease("in", 1 - d / 0.3)
    return e, x
_KN = {}
def knee_parts():
    if not _KN:
        def load(p):
            a = cv2.imread(p, cv2.IMREAD_UNCHANGED)
            if a.shape[2] == 3:
                f = a.astype(np.float32) / 255; d = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); al = 1 - np.clip((d - 0.1) / 0.2, 0, 1)
                f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 0.03)
                return np.dstack([f[..., ::-1] * al[..., None], al]).astype(np.float32)
            a = a.astype(np.float32) / 255; return np.dstack([a[..., [2, 1, 0]] * a[..., 3:4], a[..., 3]])
        _KN["body"] = load(f"{CX}/J7_knee_noarms.png"); _KN["L"] = load(PC["walk"]["L"]["file"]); _KN["R"] = load(PC["walk"]["R"]["file"])
        h, w = _KN["body"].shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _KN["xy"] = (xx, yy)
    return _KN
def walk_figure(t, ph):
    kp = knee_parts(); body = kp["body"]; xx, yy = kp["xy"]
    # legs: the two thighs swing in opposition (shear about the hips), soft split between the legs
    leg = np.clip((yy - 735) / 200.0, 0, 1)
    side = np.clip((xx - 830) / 40.0, -1, 1)
    dx = 34 * math.sin(ph) * leg * (-side)
    bodyw = cv2.remap(body, (xx - dx).astype(np.float32), yy, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    out = bodyw
    for nm, piv, amp in (("R", (965, 380), 12), ("L", (690, 380), 17)):
        a = amp * math.sin(ph + (0 if nm == "L" else math.pi))
        R = cv2.getRotationMatrix2D(piv, a, 1.0)
        arm = cv2.warpAffine(kp[nm], R, (body.shape[1], body.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        out = out * (1 - arm[..., 3:4]) + arm
    return out
def render(t):
    sh = shot_at(t); i = SHOTS.index(sh); u = ease("io", (t - sh["t0"]) / (sh["t1"] - sh["t0"]))
    dx, dy = drift(t, i + 1); ce, cx_ = cut_motion(sh, t, i)
    if sh["kind"] == "wide":
        cam = (980 + 60 * u, 545 - 10 * u, 1.0 + 0.06 * u)
        img, fgw, fgi, M = hall_bg(t, *cam, 0)
        mira = character(sh, t, "M")
        p = M @ np.array([MK["mira_head"][0] * KK, 405 * KK, 1.0])
        dip = 6 * math.sin(max(0, min(1, (t - 0.55) / 1.2)) * math.pi * 2) if 0.55 < t < 1.75 else 0   # stamping bob
        lay = place_char(mira, "M", t, float(p[0]), float(p[1]) + dip, MK["mira_face_h"] * KK * M[0, 0] * 1.35, 3, sh, extra_tilt=ce)
        img = B.over(img, B.rim(lay, 0.4))
        return img * (1 - fgw) + fgi * fgw
    if sh["kind"] == "walk":
        ph = (t - sh["t0"]) * 2 * math.pi * 0.9
        cxp = 300 + 230 * (t - sh["t0"])
        img, _, _, _ = hall_bg(t, cxp, 520, 1.45, 1.6)
        fig = walk_figure(t, ph)
        s = 1.18; bob = -9 * abs(math.sin(ph))
        Mw = np.float64([[s, 0, 760 - 830 * s + 4 * math.sin(ph / 2)], [0, s, 40 + bob]])
        lay = cv2.warpAffine(fig, Mw, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        return B.over(img, B.rim(lay, 0.45, 4, (1, -1)))
    if sh["kind"] == "track":
        stop = 10.9
        def pos(tt):
            if tt < stop - 0.9: return 260 * (tt - sh["t0"])
            q = min(0.9, tt - (stop - 0.9)); return 260 * (stop - 0.9 - sh["t0"]) + 260 * 0.9 * (1 - (1 - q / 0.9) ** 2.6) / 2.6
        v = 1.0 if t < stop - 0.9 else max(0.0, (stop - t) / 0.9) ** 1.6
        img, _, _, _ = hall_bg(t, 380 + pos(t) * 0.75, 470, 1.85, 2.2)
        ph = (t - sh["t0"]) * 2 * math.pi * 0.9
        bob = -10 * abs(math.sin(ph)) * v + (3 * math.sin((t - stop) * 9) * math.exp(-(t - stop) * 4) if t > stop else 0)
        sway = 6 * math.sin(ph) * v
        jax = character(sh, t, "J")
        lay = place_char(jax, "J", t, 760 + dx + cx_, 470 + dy, 330, 5, sh, bob, sway, extra_tilt=ce)
        return B.over(img, B.rim(lay, 0.45, 4, (1, -1)))
    if sh["kind"] == "ots":
        img, _, _, _ = hall_bg(t, 320 * KK + 40 * u, 300 * KK, 2.0 + 0.08 * u, 3.0)
        mira = character(sh, t, "M")
        img = B.over(img, B.rim(place_char(mira, "M", t, 1220 + dx * 0.6 + cx_, 500 + dy * 0.6, 270, 3, sh, extra_tilt=ce), 0.45, 4, (1, -1)))
        bk = B.pic("J7_back"); bb = cv2.boundingRect((bk[..., 3] > 0.1).astype(np.uint8))
        sc = 1080 * 0.95 / max(1, bb[3]); sp = 0.004 * math.sin(t * 2 * math.pi / 3.6)
        nodj = 3 * SM.stress_nod(lambda x: env_k(x, "J"), t, 1.0) - 5 * pre_breath(t, "J")
        Mbk = np.float64([[sc, 0, -bb[0] * sc - 80 + dx * 1.3 + 4 * math.sin(t * 1.3)], [0, sc * (1 + sp), H - (bb[1] + bb[3]) * sc + 40 + dy * 1.3 + nodj]])
        fg = cv2.GaussianBlur(cv2.warpAffine(bk, Mbk, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)), (0, 0), 5)
        return B.over(img, fg)
    k = sh["k"]; z = 1.0 + 0.045 * u
    bx, by = ((300, 300) if k == "M" else tuple(MK["cu_bg_jax"]))
    img, _, _, _ = hall_bg(t, bx * KK - 30 * u + dx * 0.5, by * KK + dy * 0.5, 2.2 * z, 3.0)
    ch = character(sh, t, k)
    lean = 0.0; ex = 0.0
    if sh.get("lean"):
        lv = Channels({"l": sh["lean"]}, {"l": 0})("l", t); lean = 3.0 * lv; ex = 28 * lv
    x, y = (1160, 470) if k == "M" else (760, 470)
    lay = place_char(ch, k, t, x + dx + cx_ + ex, y + dy, 330 * z, 3 if k == "M" else 5, sh, lean=lean, extra_tilt=ce + 1.5 * lean / 3)
    return B.over(img, B.rim(lay, 0.45, 4, (1, -1)))

# ---------------------------------------------------------------- frame: 180-degree shutter motion blur
import skia
from rig import col, P
SUB = [-0.375, -0.125, 0.125, 0.375]
SUB8 = [(-0.4375 + i * 0.125) for i in range(8)]
def fast(sh, t):
    """anything moving fast on this frame (walk, piece entering/leaving/accenting): use 8 blur samples"""
    if sh["kind"] in ("walk",): return True
    for spec in sh["pieces"].values():
        ch = Channels(spec["keys"], {"q": 0.0, "rot": 0.0})
        if abs(ch("q", t + 0.02) - ch("q", t - 0.02)) > 0.005 or abs(ch("rot", t + 0.02) - ch("rot", t - 0.02)) > 0.05: return True
    return False
def frame(t):
    sh = shot_at(t)
    subs = [min(max(t + s_ / FPS, sh["t0"]), sh["t1"] - 1e-4) for s_ in (SUB8 if fast(sh, t) else SUB)]
    img = sum(render(x) for x in subs) / len(subs)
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
    beats = [{"at_s": 0.75, "what": "Mira lifts a paper and stamps (wide)"}, {"at_s": 3.4, "what": "Jax walk-up pass (knee-up)"},
             {"at_s": 10.9, "what": "Jax stops at the counter"}, {"at_s": 18.1, "what": "Mira lifts the form"}, {"at_s": 19.2, "what": "Mira taps the form (2 taps 19.8, 20.1)"},
             {"at_s": 22.2, "what": "Jax open-palm plea"}, {"at_s": 25.0, "what": "plea, emphatic beat on 'Section twelve'"}, {"at_s": 26.45, "what": "hands down"},
             {"at_s": 29.2, "what": "Jax leans in, confidential"}, {"at_s": 32.4, "what": "Mira's almost-smile"}]
    json.dump({"name": "E01-sample7", "episode": "E01", "mix_version": 3, "duration_s": DUR,
               "note": "SAMPLE 7 v2: continuous E01 scene 3 opening (v5 script, recast stems). Built by production/tools/toon/s7.py.",
               "dialogue": [{"id": l["id"], "start_s": l["start"], "dur": round(l["dur"], 3), "text": l["text"], "src": l["src"]} for l in LINES],
               "shots": [{"id": s["id"], "kind": s["kind"], "who": s["k"], "start_s": s["t0"], "end_s": s["t1"]} for s in SHOTS],
               "cuts_s": [s["t0"] for s in SHOTS[1:]], "gesture_beats": beats,
               "loudness": {"integrated": -16.0, "true_peak_ceiling": -2.0}}, open(f"{R}/episodes/E01/sample7-shotlist.json", "w"), indent=1)
if __name__ == "__main__":
    args = sys.argv[2:]
    if "--still" in args:
        for tt in args[args.index("--still") + 1:]:
            cv2.imwrite(f"{OUT}/still_{float(tt):06.2f}.png", cv2.cvtColor(frame(float(tt)), cv2.COLOR_RGB2BGR))
        sys.exit(0)
    nf = int(DUR * FPS); a0, b0 = 0, nf
    if "--frames" in args: a0, b0 = map(int, args[args.index("--frames") + 1].split(":"))
    n = 20; sz = math.ceil((b0 - a0) / n)
    jobs = [(a0 + i * sz, min(b0, a0 + (i + 1) * sz), f"{OUT}/seg_{i:02d}.mp4") for i in range(n) if a0 + i * sz < b0]
    import multiprocessing as mpc
    w0 = time.time()
    with mpc.get_context("spawn").Pool(4) as pool: cpu = pool.map(chunk, jobs)
    open(f"{OUT}/segs.txt", "w").write("".join(f"file '{os.path.basename(j[2])}'\n" for j in jobs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/segs.txt", "-c", "copy", f"{OUT}/picture.mp4"], check=True)
    write_meta()
    json.dump({"wall_s": round(time.time() - w0, 1), "cpu_s": round(sum(cpu), 1), "cpu_s_per_video_s": round(sum(cpu) / ((b0 - a0) / FPS), 1)}, open(f"{OUT}/render.json", "w"))
    print("done")
