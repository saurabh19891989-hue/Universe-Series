#!/usr/bin/env python3
"""SAMPLE 6 stage A2 face test (about 20 s): close-ups of Mira (dry + soft), Jax (fast sell + caught out)
and the Baron (grand), with one-sheet mouth/eye sets (s6_face.py) and drawn gesture in-betweens on twos.
usage: s6_facetest.py OUTDIR [--still T ...]"""
import json, math, os, sys, subprocess, time
import numpy as np, cv2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
_a = sys.argv[:]; sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s5_build as B
import s6_smooth as SM
import s6_face as F
from rig import ease, noise1
sys.argv = _a
B.SL["dialogue"] = []          # the sample-5 subtitles are drawn by B.finish: switch them off here
W, H, FPS = B.W, B.H, B.FPS
S, CX = B.S, B.CX
OV = f"{S}/s5/s6f"
conf = json.load(open("/home/user/Universe-Series/episodes/E01/dialogue-conform.json"))
LN = {f"{sc['scene']}-{l['index']:02d}": l for sc in conf["scenes"] for l in sc["lines"]}
def stem(i): l = LN[i]; return f"{S}/e01/dialogue/{l['file_treated'] or l['file_dry']}", l["text_spoken"]
# shots: (who, base, line id, t0, t1, line start, eye mood, quiet, gesture)
SHOTS = [("mira", "M", "3-06", 0.0, 3.6, 0.55, "open", True, "form"),
         ("jax", "J", "3-11", 3.6, 8.0, 3.9, "open", False, "plea"),
         ("mira", "M", "3-20", 8.0, 11.4, 8.3, "e34", True, None),
         ("jax", "J", "3-07", 11.4, 13.8, 11.85, "wide", False, None),
         ("baron", "B", "21-11", 13.8, 20.2, 14.2, "wide", False, "finger")]
DUR = 20.2
LINES = []
import soundfile as sf
for who, k, lid, t0, t1, ls, mood, quiet, g in SHOTS:
    src, text = stem(lid)
    a, sr = sf.read(src, always_2d=True); a = a.mean(1); hop = sr // 48
    env = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(len(a) // hop)]); env /= env.max() + 1e-9
    cues = [(c["start"], c["end"], c["value"]) for c in json.load(open(f"{S}/s5/lips/{lid}.json"))["mouthCues"]] if os.path.exists(f"{S}/s5/lips/{lid}.json") else \
           [(c["start"], c["end"], c["value"]) for c in json.load(open(f"{S}/toon/lips/{os.path.basename(src).replace('_treated', '')[:-4]}.json"))["mouthCues"]]
    LINES.append(dict(id=lid, who=who, start=ls, dur=len(a) / sr, src=src, text=text, env=env, cues=cues, quiet=quiet))

# ---------------------------------------------------------------- mouth track (closures always hit)
SIZE = {"X": 0, "A": 0, "F": 1, "B": 1, "G": 1, "E": 2, "H": 2, "C": 2, "D": 3}
SMALLER = {"D": "C", "C": "B", "H": "B"}
SWAP = {"F": "E"}      # the chart's OO cell reads as a pout/kiss at full size: OO plays the slightly-rounded cell
def track(L):
    n = int(math.ceil(L["dur"] * FPS)) + 2; seq = []
    for i in range(n):
        t = i / FPS; v = "X"
        for c0, c1, vv in L["cues"]:
            if c0 <= t < c1: v = vv; break
        e = float(L["env"][min(len(L["env"]) - 1, int(t * 48))])
        v = SWAP.get(v, v)
        if L["quiet"] or e < 0.3: v = SMALLER.get(v, v)
        seq.append(v)
    for i in range(1, n - 1):                    # 2-frame minimum hold, but an M/B/P closure is never dropped
        if seq[i] != seq[i - 1] and seq[i] != seq[i + 1] and seq[i] != "A": seq[i] = seq[i - 1]
    out = seq[:]
    for i in range(1, n):                        # closed <-> wide goes through open
        if abs(SIZE[seq[i]] - SIZE[seq[i - 1]]) >= 2 and seq[i] != "A" and out[i - 1] == seq[i - 1]:
            out[i] = "C" if max(SIZE[seq[i]], SIZE[seq[i - 1]]) == 3 else "B"
    return out
for L in LINES: L["track"] = track(L)
def mouth_at(who, t):
    for L in LINES:
        if L["who"] == who and L["start"] <= t < L["start"] + L["dur"]:
            tr = L["track"]; return tr[min(len(tr) - 1, int((t - L["start"]) * FPS))]
    return "X"
def env_at(t):
    for L in LINES:
        if L["start"] <= t < L["start"] + L["dur"]: return float(L["env"][min(len(L["env"]) - 1, int((t - L["start"]) * 48))])
    return 0.0

# ---------------------------------------------------------------- eyes: blinks only between phrases
BLINK = ["e34", "near", "closed", "half", "e34"]
def blink_times(sh):
    who, k, lid, t0, t1, ls, mood, q, g = sh
    L = [x for x in LINES if x["id"] == lid][0]
    ts = [t0 + 0.25] if t0 + 0.25 + 0.21 < ls - 0.1 else []
    e = L["env"]; quiet = 0
    for i in range(len(e)):                       # phrase gaps inside the line (>0.18 s of near silence)
        quiet = quiet + 1 if e[i] < 0.06 else 0
        if quiet == 9 and 0.4 < i / 48 < L["dur"] - 0.3: ts.append(ls + i / 48 - 0.1)
    ts.append(ls + L["dur"] + 0.35)
    return ts
def eye_at(sh, t):
    who, k, lid, t0, t1, ls, mood, q, g = sh
    for bt in blink_times(sh):
        f = int(round((t - bt) * FPS))
        if 0 <= f < 5: return BLINK[f]
    if k == "M" and g == "form" and t0 + 0.35 <= t < t0 + 0.9: return "down"         # glance down at the form she lifts
    if k == "J" and lid == "3-07" and t > ls + 0.95: return "left"                     # caught out: the eyes slide away
    return mood

# ---------------------------------------------------------------- gestures (drawn in-betweens, on twos)
SEQ = {"plea": ["J5_cu", "JG_h1", "JG_h2", "JG_h3", "JG_plea"], "finger": ["BS_cu", "BG_h1", "BG_h2", "BG_h3", "BG_finger"],
       "form": ["M5_cu", "MG_h1", "MG_h2", "MG_h3", "MG_form"]}
GKEYS = {"plea": [(4.05, "in"), (7.25, "out")], "finger": [(14.45, "in"), (19.2, "out")], "form": [(0.3, "in"), (2.25, "tap"), (3.3, "out")]}
def pose_at(sh, t):
    g = sh[8]; base = {"M": "M5_cu", "J": "J5_cu", "B": "BS_cu"}[sh[1]]
    if not g: return base, 0
    seq = [p for p in SEQ[g] if os.path.exists(f"{CX}/{p}.png")]
    cur = base
    for at, what in GKEYS[g]:
        f = int((t - at) * FPS) // 2                 # on twos
        if f < 0: break
        if what == "in": cur = seq[min(len(seq) - 1, f)]
        elif what == "out": cur = seq[max(0, len(seq) - 1 - f)]
        elif what == "tap":
            taps = ["MG_form", "MG_t2", "MG_tap", "MG_tap", "MG_t2", "MG_tap", "MG_tap", "MG_t2", "MG_form"]
            taps = [p if os.path.exists(f"{CX}/{p}.png") else "MG_form" for p in taps]
            cur = taps[min(len(taps) - 1, f)] if f < len(taps) else "MG_form"
    return cur, 0

# ---------------------------------------------------------------- compositing
_IMG, _T = {}, {}
def ovl(k, kind, name):
    p = f"{OV}/{k}_{kind}_{name}.png"
    if p not in _IMG:
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
        _IMG[p] = None if im is None else cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    return _IMG[p]
def T(base, pose):
    if pose == base: return np.float64([[1, 0, 0], [0, 1, 0]])
    if (base, pose) not in _T: _T[(base, pose)] = F.pose_transform(base, pose)[0]
    return _T[(base, pose)]
def char_img(sh, t):
    k = sh[1]; base = {"M": "M5_cu", "J": "J5_cu", "B": "BS_cu"}[k]
    pose, _ = pose_at(sh, t)
    img = B.pic(pose).copy()
    Tm = T(base, pose)
    if pose != base: img = head_lock(img, base, pose, Tm)
    for kind, name in (("eyes", eye_at(sh, t)), ("mouth", mouth_at(sh[0], t))):
        o = ovl(k, kind, name)
        if o is None: o = ovl(k, kind, "open" if kind == "eyes" else "X")
        if o is None: continue
        if pose != base: o = cv2.warpAffine(o, Tm, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a = o[..., 3:4]; img[..., :3] = img[..., :3] * (1 - a) + o[..., :3] * img[..., 3:4]
    return img, base, pose, Tm
_HM = {}
def head_lock(img, base, pose, Tm):
    """paste the BASE head over a gesture drawing (registered), so the face never changes between drawings;
    pixels where the drawing differs strongly from the base (a hand, the form) stay from the drawing"""
    key = (base, pose)
    if key not in _HM:
        b = B.pic(base); h, w = img.shape[:2]
        wb = cv2.warpAffine(b, Tm, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        l = B.LM[base]; ox = np.array([p[0] for p in l["oval"]]); oy = np.array([p[1] for p in l["oval"]])
        cx, cy = ox.mean(), oy.mean(); rx, ry = (ox.max() - ox.min()) * 0.75, (oy.max() - oy.min()) * 0.78
        hm = np.zeros((b.shape[0], b.shape[1]), np.float32)
        cv2.ellipse(hm, (int(cx), int(cy - ry * 0.18)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
        face = np.zeros_like(hm); cv2.fillPoly(face, [np.array(l["oval"], np.int32)], 1.0)
        face = cv2.erode(face, np.ones((15, 15), np.uint8))
        hm = cv2.warpAffine(hm, Tm, (w, h)); face = cv2.warpAffine(face, Tm, (w, h))
        diff = (np.abs(img[..., :3] - wb[..., :3]).mean(2) > 0.22).astype(np.float32)
        diff = cv2.dilate(cv2.morphologyEx(diff, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((9, 9), np.uint8))
        m = hm * np.maximum(1 - diff, face)
        m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
        _HM[key] = (wb, m)
    wb, m = _HM[key]
    return img * (1 - m) + wb * m
_PL = {}
def plate(t):
    if "p" not in _PL: _PL["p"] = B.Plate(f"{S}/toon/plates/window.mp4")
    return SM.plate_frame(_PL["p"], t, FPS, 0.5)
def B_plate_img(t, w_px, ox, oy, gain=1.25, speed=1.0):
    f = plate(t); s = w_px / f.shape[1]
    return np.clip(cv2.warpAffine(f, np.float64([[s, 0, ox], [0, s, oy]]), (W, H), flags=cv2.INTER_LINEAR) * gain, 0, 1)
B.plate_img = B_plate_img
def frame(t):
    sh = [s for s in SHOTS if s[3] <= t < s[4]][0]
    who, k, lid, t0, t1, ls, mood, q, g = sh
    u = ease("io", (t - t0) / (t1 - t0)); z = 1.0 + 0.04 * u                        # slow push-in through the shot
    if k == "B":
        bg = B.rim_plate(t, 1.15, 2.0)
    else:
        mk = B.MARK["S5_wide2"]; kk = W / 1672
        cx, cy = [v * kk for v in mk["cu_bg_mira" if k == "M" else "cu_bg_jax"]]
        bg, _, _, _ = B.set_bg("S5_wide2", t, (cx + 30 * u, cy, 2.2 * z)); bg = cv2.GaussianBlur(bg, (0, 0), 3.0)
    img, base, pose, Tm = char_img(sh, t)
    c, fh = B.face_geo(base)
    s = (300 if k == "B" else 330) / fh * z
    x = {"M": 1160, "J": 760, "B": 1120}[k]
    tilt = 0.5 * math.sin(t * 2 * math.pi / 5.5 + t0) + SM.stress_nod(env_at, t, 1.8)
    nod = 2.0 * SM.stress_nod(env_at, t, 1.0)
    # pose -> base -> screen, so the head stays locked while the arms move
    a = math.radians(tilt); cs, sn = math.cos(a) * s, math.sin(a) * s
    A = np.array([[cs, -sn, 0], [sn, cs, 0]], np.float64); A[:, 2] = np.array([x, 470 + nod]) - A[:, :2] @ np.array(c)
    Ti = cv2.invertAffineTransform(Tm)
    M = (np.vstack([A, [0, 0, 1]]) @ np.vstack([Ti, [0, 0, 1]]))[:2]
    br = 1 + 0.005 * math.sin(t * 2 * math.pi / 3.3)
    M[:, :2] *= [[1, br], [1, br]] if False else 1
    lay = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    out = B.over(bg, B.rim(lay, 0.45, 4, (-1, -1) if k == "B" else (1, -1)))
    o = B.finish(out, t)
    for L in LINES:
        if L["start"] - 0.05 <= t < L["start"] + L["dur"] + 0.25:
            import skia
            from rig import col, P
            sf_ = skia.Surface(W, H); cv = sf_.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
            fnt = skia.Font(skia.Typeface("DejaVu Sans"), 32); tw = fnt.measureText(L["text"])
            cv.drawString(L["text"], (W - tw) / 2, H - 52, fnt, P(col("#000000", 220), 6)); cv.drawString(L["text"], (W - tw) / 2, H - 52, fnt, P(col("#ffffff")))
            aa = sf_.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al = aa[..., 3:4] / 255
            o = (o * (1 - al) + aa[..., :3] * al).astype(np.uint8)
    for tb, te in ((0, 0.3),): pass
    if t < 0.3: o = (o * (t / 0.3)).astype(np.uint8)
    if DUR - t < 0.4: o = (o * max(0, (DUR - t) / 0.4)).astype(np.uint8)
    return o
def chunk(args):
    a, b, fn = args; cv2.setNumThreads(1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", fn], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
if __name__ == "__main__":
    args = sys.argv[2:]
    if "--still" in args:
        for tt in args[args.index("--still") + 1:]:
            cv2.imwrite(f"{OUT}/still_{float(tt):06.2f}.png", cv2.cvtColor(frame(float(tt)), cv2.COLOR_RGB2BGR))
        sys.exit(0)
    nf = int(DUR * FPS); n = 8; sz = math.ceil(nf / n)
    jobs = [(i * sz, min(nf, (i + 1) * sz), f"{OUT}/seg_{i}.mp4") for i in range(n)]
    import multiprocessing as mpc
    with mpc.get_context("spawn").Pool(4) as pool: pool.map(chunk, jobs)
    open(f"{OUT}/segs.txt", "w").write("".join(f"file 'seg_{i}.mp4'\n" for i in range(n)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/segs.txt", "-c", "copy", f"{OUT}/picture.mp4"], check=True)
    # dialogue track on the same timeline
    SR = 48000; mix = np.zeros((int(DUR * SR), 2))
    for L in LINES:
        a, sr = sf.read(L["src"], always_2d=True)
        if a.shape[1] == 1: a = np.repeat(a, 2, 1)
        s0 = int(L["start"] * SR); mix[s0:s0 + len(a)] += a[:len(mix) - s0]
    import pyloudnorm as pl
    mix *= 10 ** ((-16 - pl.Meter(SR).integrated_loudness(mix)) / 20); mix = np.clip(mix, -0.89, 0.89)
    sf.write(f"{OUT}/dialogue.wav", mix.astype(np.float32), SR)
    print("done")
