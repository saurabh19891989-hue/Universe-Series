#!/usr/bin/env python3
"""SIMPLE-style face test (about 21.5 s, five shots) on the recast v5 stems.
  1 Mira (medium) lifts a customs form and taps it: "You don't have an aunt."
  2 Jax (medium) pleads with open palms: "She's very distant. Look. There's the Lunar Courier Exemption. Section twelve."
  3 Mira (close) softly: "It isn't late, Captain. It's blank."
  4 Jax (close), caught out, eyes slide away: "You don't know that."
  5 the Baron (medium, bubble helmet) raises a gloved finger: "Astride. Like a horse, but rounder."
Rig: face.py (vector eyes/brows/mouths on a blank head at frozen anchors); the finished character is moved as ONE image.
usage: render.py OUTDIR [--frames a b] [--still T ...]      (frames -> OUTDIR/frames/f_NNNN.jpg; then encode.sh)
"""
import json, math, os, sys
import numpy as np, cv2, skia, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SCR, S, P, RIG, K, RIGS
import face as F
W, H, FPS = 1920, 1080, 24
DUR = 21.5
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{S}/render"

# ------------------------------------------------------------------ easing
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def keyed(keys, t, frames=4):
    """keys: [(time, value)] ; each change eases over `frames` frames starting at its time"""
    v = keys[0][1]
    for i, (at, val) in enumerate(keys):
        if t < at: break
        prev = keys[i - 1][1] if i > 0 else val
        u = ease((t - at) / (frames / FPS))
        if isinstance(val, tuple): v = tuple(p + (q - p) * u for p, q in zip(prev, val))
        else: v = prev + (val - prev) * u
    return v

# ------------------------------------------------------------------ lines
DLG = f"{SCR}/s6/dialogue"; LIPS = f"{SCR}/s6/lips"
MAN = {l["id"]: l for l in json.load(open(f"{DLG}/manifest.json"))["lines"]}
def line(lid, start, quiet=False):
    a, sr = sf.read(f"{DLG}/{lid}.wav", always_2d=True); a = a.mean(1); hop = sr // 100
    env = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(len(a) // hop)]); env /= env.max() + 1e-9
    cues = [(c["start"], c["end"], c["value"]) for c in json.load(open(f"{LIPS}/{lid}.json"))["mouthCues"]]
    return dict(id=lid, start=start, dur=len(a) / sr, src=f"{DLG}/{lid}.wav", env=env, cues=cues, quiet=quiet,
                text=MAN[lid]["spoken"].strip())
L1 = line("E01v5_S03_L06_MIRA", 1.30, quiet=True)
L2 = line("E01v5_S03_L09_JAX", 4.65)
L3 = line("E01v5_S03_L14_MIRA", 10.45, quiet=True)
L4 = line("E01v5_S03_L07_JAX", 13.75)
L5 = line("E01v5_S13_L08_BARON", 16.75)
LINES = [L1, L2, L3, L4, L5]

def env_at(L, t):
    i = int((t - L["start"]) * 100)
    return float(L["env"][i]) if 0 <= i < len(L["env"]) else 0.0

def mouth_track(L, rest="X"):
    """per-frame mouth shape + size. Lead the sound by 1 frame; drawings on twos; closures always land;
    a large size jump gets an in-between; quiet lines never open wide; size follows loudness."""
    n = int(math.ceil(L["dur"] * FPS)) + 1
    def cue(t):
        for c0, c1, v in L["cues"]:
            if c0 <= t < c1: return v
        return "X"
    raw = [cue((i + 1) / FPS) for i in range(n)]
    raw = [{"X": rest}.get(v, v) for v in raw]
    if L["quiet"]: raw = ["C" if v == "D" else v for v in raw]
    seq = raw[:]
    for i in range(0, n, 2):                                   # on twos
        pair = raw[i:i + 2]
        v = "A" if "A" in pair and pair[0] != "A" and len(pair) > 1 else pair[0]
        if "G" in pair and v != "A": v = "G"                    # F/V lands too
        for j in range(i, min(n, i + 2)): seq[j] = v
    out = seq[:]
    for i in range(2, n, 2):                                   # in-between on big jumps (first frame of the new pair)
        a, b = seq[i - 1], seq[i]
        if a != b and abs(F.SIZE[a] - F.SIZE[b]) >= 2:
            out[i] = "C" if max(F.SIZE[a], F.SIZE[b]) == 3 else "B"
    sizes = []
    for i in range(n):
        p0 = (i // 2) * 2
        e = np.mean([env_at(L, L["start"] + (p0 + k) / FPS) for k in range(2)])
        sizes.append(0.82 + 0.38 * min(1.0, e / 0.6))
    return out, sizes
for L in LINES: L["track"], L["sizes"] = mouth_track(L)

# ------------------------------------------------------------------ shots
BL5 = [0.35, 0.75, 1.0, 0.6, 0.25]                            # the 5 blink steps of the upper lid
def blink(base_lid, blinks, t):
    for b in blinks:
        f = int(round((t - b) * FPS))
        if 0 <= f < 5: return base_lid + (1 - base_lid) * BL5[f]
    return base_lid
def poses_on_twos(seq, t0, t):
    """play a list of drawings from t0, each held 2 frames; returns the current drawing or None before t0"""
    if t < t0: return None
    f = int(round((t - t0) * FPS)) // 2
    return seq[min(len(seq) - 1, f)]
def pose_from(plan, t, default):
    cur = default
    for t0, seq in plan:
        p = poses_on_twos(seq, t0, t)
        if p is not None: cur = p
    return cur

SHOTS = [
 dict(k="mira", t0=0.0, t1=4.2, L=L1, kind="med", flip=False, sx=760, sy=420, s=1.25, hall=(560, 330, 1.75),
      pose=[(0.0, ["g2b"]), (0.55, ["g2b", "g25b", "g3b"]), (1.62, ["g6b", "g5t", "g5b", "g5t", "g5b", "g5b"])],
      lid=[(0.0, 0.45), (1.05, 0.2)], gaze=[(0.0, (0.1, 0.9)), (1.05, (0.5, 0.0))],
      brow=[(0.0, (0, 0, 0, 0)), (1.05, (1.0, 0, 0, 3.5))], blinks=[3.3]),
 dict(k="jax", t0=4.2, t1=10.0, L=L2, kind="med", flip=True, sx=930, sy=400, s=1.1, hall=(1120, 330, 1.75),
      pose=[(4.45, ["g1", "g2", "g3"]), (5.86, ["g35", "g4"]), (6.30, ["g35", "g3"]), (7.70, ["g35", "g4"]),
            (8.70, ["g35", "g3"]), (9.25, ["g3", "g2", "g1", "blank"])],
      lid=[(4.2, 0.05)], gaze=[(4.2, (0.45, 0.0))],
      brow=[(4.2, (2.0, 3.0, 0, 0)), (5.86, (4.0, 1.0, 0, 0)), (6.3, (2.0, 3.0, 0, 0)), (7.7, (4.5, 1.5, 0, 0))],
      blinks=[7.56, 9.55]),
 dict(k="mira", t0=10.0, t1=13.4, L=L3, kind="cu", flip=False, sx=820, sy=560, s=2.0, hall=(470, 300, 2.5),
      pose=[(10.0, ["g3b"])], rest="S",
      lid=[(10.0, 0.22)], gaze=[(10.0, (0.55, 0.05))],
      brow=[(10.0, (0.5, 2.0, 0, 0))], blinks=[11.62, 12.95]),
 dict(k="jax", t0=13.4, t1=16.0, L=L4, kind="cu", flip=True, sx=1100, sy=560, s=2.0, hall=(1150, 300, 2.5),
      pose=[(13.4, ["blank"])],
      lid=[(13.4, 0.05), (13.58, -0.14), (14.78, 0.18)], gaze=[(13.4, (0.5, 0.0)), (14.78, (-0.95, 0.15))],
      brow=[(13.4, (1.0, 0, 0, 0)), (13.58, (6.0, 1.0, 0, 0)), (14.78, (1.5, 0, 2.5, 0))], blinks=[15.5], gaze_frames=3),
 dict(k="baron", t0=16.0, t1=21.5, L=L5, kind="plate", flip=False, sx=760, sy=480, s=1.18,
      pose=[(16.0, ["blank"]), (16.42, ["g1", "g15", "g25", "g2", "g3"]), (18.55, ["g2", "g25", "g3"]), (19.75, ["g2", "g25", "g15", "g1", "blank"])],
      lid=[(16.0, 0.1), (16.75, 0.0), (17.7, 0.12)], gaze=[(16.0, (0.2, -0.3)), (16.7, (0.15, -0.8)), (17.7, (0.3, 0.0))],
      brow=[(16.0, (2.0, 0, 0, 0)), (16.6, (7.0, 0, 0, 0)), (17.7, (4.0, 0, 0, 2.0))], blinks=[17.45, 20.6]),
]
def shot_at(t):
    for s in SHOTS:
        if s["t0"] <= t < s["t1"]: return s
    return SHOTS[-1]

def face_state(sh, t):
    L = sh["L"]; m, size = sh.get("rest", "X"), 1.0
    if L["start"] <= t < L["start"] + L["dur"]:
        i = min(len(L["track"]) - 1, int((t - L["start"]) * FPS)); m, size = L["track"][i], L["sizes"][i]
        if m == "X": m = sh.get("rest", "X")
    lid = blink(keyed(sh["lid"], t, 3), sh["blinks"], t)
    gaze = keyed(sh["gaze"], t, sh.get("gaze_frames", 3))
    b = keyed(sh["brow"], t, 4)
    jaw = F.JAW[m] * 4.0 * size
    lift = (F.JAW[m] * 9.0 + (2.5 if m in ("B", "G") else 0)) * size
    return dict(mouth=m, size=size, lid=lid, gaze=gaze, brow=(b[0], b[1], b[2], b[3]), jaw=jaw, lift=lift)

# ------------------------------------------------------------------ pictures
_BODY = {}
def body(c, p):
    key = (c, p)
    if key not in _BODY:
        f = f"{RIG}/{c}_{p}.png"
        if not os.path.exists(f): f = f"{RIG}/{c}_blank.png"
        _BODY[key] = cv2.cvtColor(cv2.imread(f, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    return _BODY[key]

class Plate:
    def __init__(self, p): self.cap = cv2.VideoCapture(p); self.n = int(self.cap.get(7)); self.pos = -2; self.f = None
    def frame(self, i):
        i = i % self.n
        if i != self.pos:
            if i != self.pos + 1: self.cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, f = self.cap.read(); self.f = f[:, :, ::-1].astype(np.float32) / 255; self.pos = i
        return self.f
_PL = {}
def plate(t, speed=0.5):
    if "p" not in _PL: _PL["p"] = Plate(f"{SCR}/toon/plates/window.mp4")
    p = t * FPS * speed; i = int(p); k = p - i
    a = _PL["p"].frame(i).copy(); b = _PL["p"].frame(i + 1); return a * (1 - k) + b * k

_HALL = {}
def hall_world():
    if "w" in _HALL: return _HALL["w"]
    im = cv2.imread(f"{P}/hall.png")[:, :, ::-1].astype(np.float32) / 255
    lum = im.max(2); win = np.zeros(lum.shape, np.uint8)
    win[125:512, 365:1560] = (lum[125:512, 365:1560] < 0.10)
    n, lab, st, _ = cv2.connectedComponentsWithStats(win, 8); big = np.argmax(st[1:, 4]) + 1
    win = cv2.GaussianBlur((lab == big).astype(np.float32), (0, 0), 0.8)
    fg = np.zeros(lum.shape, np.float32); cv2.fillPoly(fg, [np.array([[215, 603], [1642, 603], [1642, 941], [215, 941]], np.int32)], 1.0)
    _HALL["w"] = (im, win, cv2.GaussianBlur(fg, (0, 0), 0.8)); return _HALL["w"]
def hall_bg(t, cam, u):
    """cam = (cx, cy, zoom) on the 1672-px hall picture; the NASA plate sits in the black window with slower parallax"""
    im, win, fg = hall_world(); cx, cy, z = cam; z = z * (1 + 0.03 * u)
    k = W / 1672 * z
    M = np.float64([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
    pl = plate(t)                                              # plate px -> hall px: 1:1, shifted, slower parallax
    par = (cx - 836) * 0.25
    Pm = M @ np.float64([[1, 0, 65 + par], [0, 1, 5], [0, 0, 1]])
    plw = np.clip(cv2.warpAffine(pl, Pm, (W, H), flags=cv2.INTER_LINEAR) * 1.3, 0, 1)
    bg = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    wm = cv2.warpAffine(win, M, (W, H))[..., None]
    bg = bg * (1 - wm) + plw * wm
    fgm = cv2.warpAffine(fg, M, (W, H))[..., None]; fgi = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)
    return bg, fgm, fgi
def plate_bg(t, u):
    pl = plate(t, 0.5); z = 1.6 * (1 + 0.03 * u)            # Earth (plate x~930) to the right of the Baron, lit limb behind him
    M = np.float64([[z, 0, 1400 - 930 * z], [0, z, 560 - 460 * z]])
    return np.clip(cv2.warpAffine(pl, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * 1.35 + 0.02, 0, 1)

# ------------------------------------------------------------------ character layer
def char_rgba(sh, t):
    c = sh["k"]; p = pose_from(sh["pose"], t, "blank")
    return F.render_head(c, body(c, p), face_state(sh, t)), p
def head_motion(sh, t):
    L = sh["L"]; e = 0.0
    for d in (0.0, 0.04, 0.08, 0.12): e += env_at(L, t - d) / 4
    tilt = 0.45 * math.sin(2 * math.pi * t / 5.1 + sh["t0"]) + 0.35 * e
    nod = 3.0 * e + 1.0 * math.sin(2 * math.pi * t / 3.7 + 1.0)
    return tilt, nod
def place(sh, t, img):
    c = sh["k"]; r = RIGS[c]; nx, ny = r["nose_base"][0] * K, r["nose_base"][1] * K
    u = ease((t - sh["t0"]) / (sh["t1"] - sh["t0"]))
    s = sh["s"] / K * (1 + 0.035 * u)              # sh['s'] = screen px per picture px
    tilt, nod = head_motion(sh, t)
    a = math.radians(tilt * (-1 if sh["flip"] else 1)); f = -1 if sh["flip"] else 1
    A = np.array([[math.cos(a) * s * f, -math.sin(a) * s], [math.sin(a) * s * f, math.cos(a) * s]])
    tx = np.array([sh["sx"], sh["sy"] + nod * sh["s"]]) - A @ np.array([nx, ny])
    M = np.hstack([A, tx[:, None]])
    lay = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype(np.float32) / 255
    return lay, u

def subtitle(o, t):
    L = None
    for l in LINES:
        if l["start"] - 0.05 <= t < l["start"] + l["dur"] + 0.25: L = l
    if not L: return o
    sf_ = skia.Surface(W, H); cv = sf_.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
    fnt = skia.Font(skia.Typeface("DejaVu Sans"), 30); tw = fnt.measureText(L["text"])
    st = skia.Paint(Color=skia.Color(0, 0, 0, 230), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeJoin=skia.Paint.kRound_Join)
    cv.drawString(L["text"], (W - tw) / 2, H - 38, fnt, st); cv.drawString(L["text"], (W - tw) / 2, H - 38, fnt, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    a = sf_.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al = a[..., 3:4] / 255
    return (o * (1 - al) + a[..., :3] * al).astype(np.uint8)

def frame(t):
    sh = shot_at(t)
    img, p = char_rgba(sh, t)
    lay, u = place(sh, t, img)
    if sh["kind"] == "plate":
        bg = plate_bg(t, u); fgm = None
    else:
        bg, fgm, fgi = hall_bg(t, sh["hall"], u)
        bg = cv2.GaussianBlur(bg, (0, 0), 2.2 if sh["kind"] == "med" else 3.2)
    if sh["k"] == "baron":                                     # the bubble glass: faint tint + a soft edge glow where the helmet is
        pass
    # soft contact shadow of the character on the wall behind (flat style: one offset shadow tone)
    sha = cv2.GaussianBlur(np.roll(lay[..., 3], (14, -18 if sh["flip"] else 18), (0, 1)), (0, 0), 10)[..., None] * 0.22
    if sh["kind"] == "plate": sha = sha * 0
    o = bg * (1 - sha)
    o = o * (1 - lay[..., 3:]) + lay[..., :3] * lay[..., 3:]
    if fgm is not None and sh["kind"] == "med": o = o * (1 - fgm) + fgi * fgm
    o = np.clip(o, 0, 1)
    o = (o * 255 + 0.5).astype(np.uint8)
    o = subtitle(o, t)
    if t < 0.25: o = (o * (t / 0.25)).astype(np.uint8)
    if DUR - t < 0.4: o = (o * max(0, (DUR - t) / 0.4)).astype(np.uint8)
    return o

def run_frames(a, b):
    cv2.setNumThreads(1); os.makedirs(f"{OUT}/frames", exist_ok=True)
    for i in range(a, b):
        cv2.imwrite(f"{OUT}/frames/f_{i:04d}.jpg", cv2.cvtColor(frame(i / FPS), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])

def mix():
    import pyloudnorm as pl
    SR = 48000; m = np.zeros((int(DUR * SR), 2))
    for L in LINES:
        a, sr = sf.read(L["src"], always_2d=True)
        if sr != SR: a = cv2.resize(a.astype(np.float32), (a.shape[1], int(len(a) * SR / sr)), interpolation=cv2.INTER_LINEAR)
        if a.shape[1] == 1: a = np.repeat(a, 2, 1)
        s0 = int(L["start"] * SR); m[s0:s0 + len(a)] += a[:len(m) - s0]
    lufs = pl.Meter(SR).integrated_loudness(m); m *= 10 ** ((-16 - lufs) / 20); m = np.clip(m, -0.89, 0.89)
    sf.write(f"{OUT}/dialogue.wav", m.astype(np.float32), SR)
    print("mix LUFS after:", round(pl.Meter(SR).integrated_loudness(m), 2))

if __name__ == "__main__":
    args = sys.argv[2:]; os.makedirs(OUT, exist_ok=True)
    if "--still" in args:
        for tt in args[args.index("--still") + 1:]:
            cv2.imwrite(f"{OUT}/still_{float(tt):06.2f}.png", cv2.cvtColor(frame(float(tt)), cv2.COLOR_RGB2BGR))
        sys.exit(0)
    if "--frames" in args:
        i = args.index("--frames"); run_frames(int(args[i + 1]), int(args[i + 2])); sys.exit(0)
    if "--mix" in args: mix(); sys.exit(0)
    nf = int(DUR * FPS); n = 4; sz = math.ceil(nf / n)
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(4) as pool:
        pool.starmap(run_frames, [(i * sz, min(nf, (i + 1) * sz)) for i in range(n)])
    mix(); print("frames done", nf)
