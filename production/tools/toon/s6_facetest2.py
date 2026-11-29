#!/usr/bin/env python3
"""SAMPLE 6 face test, QA fix pass (recast v5 stems). Five close shots: Mira dry (form rise + tap from the
shoulder), Jax fast sell (plea + emphatic beat, no blink), Mira soft, Jax caught out (eyes widen, slide away
through a halfway gaze), the Baron (gloved finger: rise, wag, drop, re-raise).
Face rules: one-sheet mouth/eye sets (s6_face.py); base moustache/nose/chin tuft kept; blinks only in pauses
and never within 6 frames of a cut; gaze changes go through a halfway drawing; drawings on twos.
usage: s6_facetest2.py OUTDIR [--still T ...]"""
import json, math, os, sys, subprocess
import numpy as np, cv2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
_a = sys.argv[:]; sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s5_build as B
import s6_smooth as SM
import s6_face as F
from rig import ease
sys.argv = _a
B.SL["dialogue"] = []
W, H, FPS = B.W, B.H, B.FPS
S, CX = B.S, B.CX
OV = f"{S}/s5/s6f"
REG = json.load(open(f"{OV}/reg.json"))
import soundfile as sf
def line(lid, start, quiet):
    src = f"{S}/s6/dialogue/{lid}.wav"; a, sr = sf.read(src, always_2d=True); a = a.mean(1); hop = sr // 48
    env = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(len(a) // hop)]); env /= env.max() + 1e-9
    j = json.load(open(f"{S}/s6/lips/{lid}.json"))
    text = [l for l in json.load(open(f"{S}/s6/dialogue/manifest.json"))["lines"] if l["id"] == lid][0]["spoken"]
    return dict(id=lid, start=start, dur=len(a) / sr, src=src, env=env, quiet=quiet, text=text,
                cues=[(c["start"], c["end"], c["value"]) for c in j["mouthCues"]])
# shot: k, t0, t1, line, eye plan [(t, state)], gesture key list [(t, [drawings...])] (each drawing held 2 frames)
L1 = line("E01v5_S03_L06_MIRA", 1.30, True)
L2 = line("E01v5_S03_L09_JAX", 4.65, False)
L3 = line("E01v5_S03_L14_MIRA", 10.45, True)
L4 = line("E01v5_S03_L07_JAX", 13.75, False)
L5 = line("E01v5_S13_L08_BARON", 16.75, False)
RISE_M = ["M5_cu", "MG_h1", "MG3_h15", "MG_h2", "MG2_h25", "MG_h3", "MG3_h35", "MG_form"]
TAP_IN = ["MG_form", "MG3_tA0", "MG2_tA", "MG2_tB", "MG_tap"]
RISE_B = ["BS_cu", "BG4_e1", "BG4_e2", "BG3_h05", "BG2_h1", "BG3_h15", "BG2_h2", "BG3_h25", "BG2_h3", "BG3_h35", "BG2_finger"]
P2 = ["JG_plea", "JG3_p05", "JG3_p1", "JG3_p15", "JG2_plea2"]
SHOTS = [
 dict(k="M", t0=0.0, t1=4.2, line=L1, scale=330, x=1160, y=470,
      eyes=[(0.0, "open"), (0.40, "hdown"), (0.48, "down"), (1.00, "hdown"), (1.08, "open")],
      blinks=[2.45],
      gest=[(0.0, "ARM"), (2.50, TAP_IN), (3.0, ["MG_tap", "MG2_tB", "MG_tap"]), (3.3, ["MG_tap", "MG2_tB", "MG2_tA", "MG3_tA0", "MG_form"])]),
 dict(k="J", t0=4.2, t1=10.0, line=L2, scale=250, x=860, y=360,
      eyes=[(4.2, "open")], blinks=[],                                         # "(without a blink)"
      gest=[(4.45, ["J5_cu", "JG_h1", "JG_h2", "JG_h3", "JG_plea"]), (7.85, P2), (8.45, P2[::-1]),
            (9.15, ["JG_plea", "JG_h3", "JG_h2", "JG_h1", "J5_cu"])]),
 dict(k="M", t0=10.0, t1=13.4, line=L3, scale=330, x=1160, y=470,
      eyes=[(10.0, "open")], blinks=["phrase", 12.62], gest=[]),
 dict(k="J", t0=13.4, t1=16.0, line=L4, scale=330, x=760, y=470,
      eyes=[(13.4, "open"), (13.62, "wider_h"), (13.70, "wider"), (14.75, "wider_h"), (14.83, "hleft"), (14.91, "left")], blinks=[], gest=[]),
 dict(k="B", t0=16.0, t1=21.5, line=L5, scale=300, x=1120, y=430,
      eyes=[(16.0, "open")], blinks=["phrase", 19.6],
      gest=[], arm=True),
]
DUR = 21.5
BASE = {"M": "M5_cu", "J": "J5_cu", "B": "BS_cu"}
LINES = [s["line"] for s in SHOTS]

# ---------------------------------------------------------------- mouths
SIZE = {"X": 0, "A": 0, "F": 1, "B": 1, "G": 1, "E": 2, "H": 2, "C": 2, "D": 3}
def track(L, k):
    n = int(math.ceil(L["dur"] * FPS)) + 2; seq = []
    for i in range(n):
        t = i / FPS; v = "X"
        for c0, c1, vv in L["cues"]:
            if c0 <= t < c1: v = vv; break
        e = float(L["env"][min(len(L["env"]) - 1, int(t * 48))])
        v = {"F": "E"}.get(v, v)                       # OO plays the slightly-rounded cell (the OO cell reads as a kiss)
        if k == "B" and v == "H": v = "C"              # the Baron's L cell pushes the tongue out
        if k == "M" and v == "A": v = "X"              # Mira's pressed cell steps sideways: her rest lips are the closure
        if k == "J" and v in ("B", "A"): v = "X"      # Jax: closures and the square-teeth cell play his base rest mouth
        if L["quiet"] and v == "D": v = "C"
        if (L["quiet"] or e < 0.3) and v == "C" and k != "M": v = "B"
        if k == "J" and v == "B": v = "G" if False else "X"   # Jax's teeth-together cell (square teeth) is never used
        seq.append(v)
    for i in range(1, n - 1):                          # 2-frame minimum hold; closures never dropped
        if seq[i] != seq[i - 1] and seq[i] != seq[i + 1] and seq[i] not in ("A", "X", "G"): seq[i] = seq[i - 1]
    for i in range(1, n - 1):                          # F/V: hold the lip-under-teeth drawing for 2 frames
        if seq[i] == "G" and seq[i - 1] != "G" and seq[i + 1] != "G": seq[i + 1] = "G"
    out = seq[:]
    for i in range(1, n):                              # closed <-> wide passes through open
        if abs(SIZE[seq[i]] - SIZE[seq[i - 1]]) >= 2 and seq[i] not in ("A", "X") and out[i - 1] == seq[i - 1]:
            out[i] = "C" if max(SIZE[seq[i]], SIZE[seq[i - 1]]) == 3 else "B"
    run = 1                                            # no held toothy shape longer than 5 frames mid-line
    for i in range(1, n):
        run = run + 1 if out[i] == out[i - 1] else 1
        if out[i] in ("B", "C") and run == 6: out[i] = "E" if k != "M" else "B"; run = 0
    return out
for s in SHOTS:
    s["line"]["track"] = track(s["line"], s["k"])
    if s["k"] == "J": s["line"]["track"] = ["X" if v in ("B", "G") else v for v in s["line"]["track"]]   # G leaves a stubble smudge
def mouth(sh, t):
    L = sh["line"]
    if L["start"] <= t < L["start"] + L["dur"]:
        tr = L["track"]; return tr[min(len(tr) - 1, int((t - L["start"]) * FPS))]
    return "X"
def env_at(t):
    for L in LINES:
        if L["start"] <= t < L["start"] + L["dur"]: return float(L["env"][min(len(L["env"]) - 1, int((t - L["start"]) * 48))])
    return 0.0

# ---------------------------------------------------------------- eyes
def blink_times(sh):
    out = []
    for b in sh["blinks"]:
        if b == "phrase":
            L = sh["line"]; e = L["env"]; q = 0
            for i in range(len(e)):
                q = q + 1 if e[i] < 0.06 else 0
                if q == 7 and 0.3 < i / 48 < L["dur"] - 0.3: out.append(L["start"] + i / 48 - 0.08); break
        else: out.append(b)
    return [b for b in out if b + 0.21 <= sh["t1"] - 0.25]          # never within 6 frames of the cut
BLINK = {"open": ["e34", "half", "closed", "half", "e34"], "B_open": ["e34", "near", "closed", "near", "e34"], "left": ["L34", "Lhalf", "Lnear", "Lhalf", "L34"],
         "down": ["Dhalf", "Dhalf", "closed", "Dhalf", "Dhalf"]}
def eye_state(sh, t):
    st = sh["eyes"][0][1]
    for at, s in sh["eyes"]:
        if t >= at: st = s
    for bt in blink_times(sh):
        f = int(round((t - bt) * FPS))
        if 0 <= f < 5: return BLINK.get(("B_" if sh["k"] == "B" else "") + st, BLINK.get(st, BLINK["open"]))[f]
    return st

# ---------------------------------------------------------------- poses (drawings on twos)
def pose(sh, t):
    cur = BASE[sh["k"]]
    for at, seq in sh["gest"]:
        if seq == "ARM": cur = "MG_form"; continue
        f = int((t - at) * FPS) // 2
        if f < 0: break
        cur = seq[min(len(seq) - 1, f)]
    return cur if os.path.exists(f"{CX}/{cur}.png") else BASE[sh["k"]]

_IMG, _T, _HM = {}, {}, {}
def ovl(k, name):
    for kind in ("mouth", "eyes", "eyes2"):
        p = f"{OV}/{k}_{kind}_{name}.png"
        if os.path.exists(p):
            if p not in _IMG: _IMG[p] = cv2.cvtColor(cv2.imread(p, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
            return _IMG[p]
    return None
def T(base, p):
    if p == base: return np.float64([[1, 0, 0], [0, 1, 0]])
    if (base, p) not in _T: _T[(base, p)] = F.pose_transform(base, p)[0]
    return _T[(base, p)]
def head_lock(img, base, p, Tm):
    key = (base, p)
    if key not in _HM:
        b = B.pic(base); h, w = img.shape[:2]   # img = the pose drawing
        wb = cv2.warpAffine(b, Tm, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        l = B.LM[base]; ox = np.array([q[0] for q in l["oval"]]); oy = np.array([q[1] for q in l["oval"]])
        rx, ry = (ox.max() - ox.min()) * 0.75, (oy.max() - oy.min()) * 0.78
        hm = np.zeros(b.shape[:2], np.float32); cv2.ellipse(hm, (int(ox.mean()), int(oy.mean() - ry * 0.18)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
        face = np.zeros_like(hm); cv2.fillPoly(face, [np.array(l["oval"], np.int32)], 1.0); face = cv2.erode(face, np.ones((15, 15), np.uint8))
        hm = cv2.warpAffine(hm, Tm, (w, h)); face = cv2.warpAffine(face, Tm, (w, h))
        diff = (np.abs(img[..., :3] - wb[..., :3]).mean(2) > 0.12).astype(np.float32)
        diff = cv2.dilate(cv2.morphologyEx(diff, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((21, 21), np.uint8))
        _HM[key] = (wb, cv2.GaussianBlur(hm * np.maximum(1 - diff, face), (0, 0), 6)[..., None])
    wb, m = _HM[key]
    return img * (1 - m) + wb * m
TUFT = {}
def chin_tuft(img, k, m):
    """Jax: the base chin tuft, moved down with the jaw, always on top of the mouth patch"""
    if k != "J" or m in ("X", "A"): return img
    if "J" not in TUFT:
        l = B.LM["J5_cu"]; b = B.pic("J5_cu"); (cx, cy), w = l["mouth_c"], l["mouth_w"]
        y0, y1 = int(l["lip_bot"][1] + 0.04 * w), int(l["chin"][1] - 0.02 * w)
        mk = np.zeros(b.shape[:2], np.float32); cv2.ellipse(mk, (int(cx + 0.08 * w), int((y0 + y1) / 2)), (int(0.44 * w), int((y1 - y0) / 2)), 0, 0, 360, 1.0, -1)
        TUFT["J"] = (b, cv2.GaussianBlur(mk, (0, 0), 4)[..., None])
    b, mk = TUFT["J"]; dy = max(0.0, REG.get("jaw", {}).get(f"J_{m}", 0.0))
    M = np.float64([[1, 0, 0], [0, 1, dy]])
    bs = cv2.warpAffine(b, M, (b.shape[1], b.shape[0])); ms = cv2.warpAffine(mk, M, (b.shape[1], b.shape[0]))[..., None]
    return img * (1 - ms) + bs * ms
FIN = {"pivot": (300.0, 650.0), "c": (300.0, 470.0), "rx": 140.0, "ry": 250.0}
def finger_angle(t):
    """wag on 'horse' (17.55-18.15), dip and re-raise on 'rounder' (18.3-19.0); degrees, + = tip forward"""
    t = (int(t * FPS) // 2) * 2 / FPS                  # on twos
    a = 0.0
    if 17.5 <= t < 18.2: a = 7.0 * math.sin((t - 17.5) / 0.7 * 2 * math.pi * 1.5)
    if 18.3 <= t < 19.0: a = 16.0 * math.sin((t - 18.3) / 0.7 * math.pi)
    return a
_FW = {}
def finger_warp(img, ang):
    if abs(ang) < 0.05: return img
    h, w = img.shape[:2]
    if "w" not in _FW:
        wt = np.zeros((h, w), np.float32); cv2.ellipse(wt, (int(FIN["c"][0]), int(FIN["c"][1])), (int(FIN["rx"]), int(FIN["ry"])), 0, 0, 360, 1.0, -1)
        _FW["w"] = cv2.GaussianBlur(wt, (0, 0), 30); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _FW["xy"] = (xx, yy)
    wt = _FW["w"]; xx, yy = _FW["xy"]; px, py = FIN["pivot"]
    a = -math.radians(ang) * wt; ca, sa = np.cos(a), np.sin(a)
    sx = px + ca * (xx - px) - sa * (yy - py); sy = py + sa * (xx - px) + ca * (yy - py)
    return cv2.remap(img, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
# the Baron's moustache talks: halves lift and spread on open shapes (warp of the moustache layer)
LIFT = {"D": 13, "C": 9, "E": 9, "H": 7, "B": 4, "G": 4, "F": 2}
_MW = {}
def moustache_warp(img, m):
    lift = LIFT.get(m, 0)
    if lift == 0: return img
    h, w = img.shape[:2]
    if "w" not in _MW:
        b = B.pic("BS_cu")[..., :3] * 255; sat = b.max(2) - b.min(2)
        mous = ((b.min(2) > 150) & (sat < 70)).astype(np.uint8)
        l = B.LM["BS_cu"]; cx = l["mouth_c"][0]
        reg = np.zeros((h, w), np.uint8); reg[300:560, int(cx - 240):int(cx + 260)] = 1
        mous = cv2.morphologyEx(mous * reg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        wt = cv2.GaussianBlur(mous.astype(np.float32), (0, 0), 14)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        _MW["w"] = wt; _MW["xy"] = (xx, yy); _MW["cx"] = cx
    wt = _MW["w"]; xx, yy = _MW["xy"]; cx = _MW["cx"]
    spread = np.clip((xx - cx) / 220.0, -1, 1) * lift * 0.45
    return cv2.remap(img, (xx - spread * wt).astype(np.float32), (yy + lift * wt).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))

CANVAS = [None]
_ARM = {}
def baron_arm_angle(t):
    """the whole raised arm as one painted piece, rotated about its root at the bottom of the picture:
    rises from out of frame over 1.2 s, holds, lowers out over 1.2 s (on ones: peak about 35 px/frame at 720p)"""
    if t < 16.0: return -95.0
    if t < 17.2: return -95.0 * (1 - ease("io", (t - 16.0) / 1.2))
    if t < 19.35: return 0.0
    return -95.0 * ease("io", min(1.0, (t - 19.35) / 1.2))
ARMS = {"B": dict(base="BS_cu", pose="BG2_finger", mask="armmask.png", pivot=(380.0, 930.0), wrist=(290.0, 640.0)),
        "M": dict(base="M5_cu", pose="MG_form", mask="armmask_m.png", pivot=(300.0, 930.0), wrist=(300.0, 640.0))}
def mira_arm_angle(t):
    if t < 0.12: return -80.0
    return -80.0 * (1 - ease("io", min(1.0, (t - 0.12) / 1.1)))
def baron_pose(t, face_img, Tm_unused, k="B"):
    cfg = ARMS[k]
    if k not in _ARM:
        Tm = T(cfg["base"], cfg["pose"]); fin = B.pic(cfg["pose"]); h, w = fin.shape[:2]
        bw = cv2.warpAffine(B.pic(cfg["base"]), Tm, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        m = cv2.imread(f"{S}/s5/{cfg['mask']}", 0).astype(np.float32) / 255
        m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
        _ARM[k] = dict(Tm=Tm, body=fin * (1 - m) + bw * m, arm=fin * m)
    A_ = _ARM[k]
    ang = baron_arm_angle(t) if k == "B" else mira_arm_angle(t)
    arm = finger_warp(A_["arm"], finger_angle(t)) if (k == "B" and ang > -1) else A_["arm"]
    if ang < -0.05:
        q = -ang / (95.0 if k == "B" else 80.0)          # 1 = fully down, 0 = up
        R = cv2.getRotationMatrix2D(cfg["wrist"], 18.0 * q if k == "B" else -14.0 * q, 1.0)
        R[1, 2] += q * (720.0 if k == "B" else 640.0)   # the arm comes up from below, out of the body
        arm = cv2.warpAffine(arm, R, (arm.shape[1], arm.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    body = A_["body"]
    Tm = A_["Tm"]
    face = cv2.warpAffine(face_img, Tm, (body.shape[1], body.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    hm = np.zeros(body.shape[:2], np.float32); l = B.LM[cfg["base"]]
    cv2.fillPoly(hm, [np.array(l["oval"], np.int32)], 1.0); hm = cv2.GaussianBlur(cv2.dilate(hm, np.ones((61, 61), np.uint8)), (0, 0), 8)
    hm = cv2.warpAffine(hm, Tm, (body.shape[1], body.shape[0]))[..., None]
    out = body * (1 - hm) + face * hm
    return out * (1 - arm[..., 3:4]) + arm, Tm

# ---------------------------------------------------------------- head-locked talking face (pass 4)
OV2 = f"{S}/s5/s6f2"
AL = json.load(open(f"{OV2}/align.json"))
DROP = {k: dict(AL[f"{k}_drop"]) for k in "JM"}
DROP["B"] = {"X": 0, "A": 0, "B": 4, "G": 4, "F": 6, "E": 12, "H": 10, "C": 12, "D": 18}
_FC = {}
def cell2(k, name):
    key = (k, name)
    if key not in _FC:
        im = cv2.imread(f"{OV2}/{k}_mouth_{name}.png")
        _FC[key] = None if im is None else im[:, :, ::-1].astype(np.float32) / 255
    return _FC[key]
def jaw_at(sh, t):
    """jaw drop (base px): the shape's lower-lip drop, smoothed over 5 frames (1-2-3-2-1)"""
    L = sh["line"]; k = sh["k"]; acc = 0.0
    for d, wgt in zip((-2, -1, 0, 1, 2), (1, 2, 3, 2, 1)):
        acc += wgt * DROP[k].get(mouth(sh, t + d / FPS), 0.0)
    return acc / 9.0
_JW = {}
def jaw_warp(img, k, jaw):
    """purely vertical warp of the base lower face: zero above the lip line, full from the lower lip to the
    chin, back to zero below the chin and toward the cheeks/ears. No horizontal component."""
    if abs(jaw) < 0.05: return img
    h, w = img.shape[:2]
    if k not in _JW:
        l = B.LM[BASE[k]]; (cx, cy), mw = l["mouth_c"], l["mouth_w"]; lb, ch = l["lip_bot"][1], l["chin"][1]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        wy = np.clip((yy - cy) / max(4, lb - cy), 0, 1)
        wy = np.where(yy > ch, np.clip(1 - (yy - ch) / (0.55 * mw), 0, 1), wy)
        dxn = np.abs(xx - cx) / mw
        wx = np.clip((1.15 - dxn) / 0.55, 0, 1); wx = wx * wx * (3 - 2 * wx)
        _JW[k] = (xx, yy, wy * wx)
    xx, yy, wt = _JW[k]
    return cv2.remap(img, xx, (yy - jaw * wt).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
_PM = {}
def mouth_patch(img, k, m, jaw):
    """only the mouth (lips, opening, teeth, tongue) from the aligned chart cell, on the face midline"""
    if m == "X" and k in "BJ": return img                # Jax/Baron at rest: the base mouth itself
    c = cell2(k, m)
    if c is None: return img
    l = B.LM[BASE[k]]; (cx, cy), mw = l["mouth_c"], l["mouth_w"]; lt, lb = l["lip_top"][1], l["lip_bot"][1]
    d = DROP[k].get(m, 0.0)
    key = (k, m)
    if key not in _PM:
        h, w = img.shape[:2]; msk = np.zeros((h, w), np.float32)
        top = lt - (3 if k == "J" else 0.10 * mw) if k != "B" else 462
        bot = lb + d + 0.07 * mw
        rx = 0.64 * mw if k != "B" else 0.40 * mw
        if k == "B":
            cv2.rectangle(msk, (int(cx - rx), int(top)), (int(cx + rx), int(bot)), 1.0, -1)
            msk = cv2.GaussianBlur(msk, (0, 0), max(2.5, 0.035 * mw))
        else:
            # the drawn mouth itself: where this shape OR the chart's rest shape differs from the base, plus the
            # base lips; closed, holes filled, a soft edge that lands on skin (never a box)
            basei = B.pic(BASE[k])[..., :3]; cX = cell2(k, "X")
            region = np.zeros((h, w), np.uint8)
            if k == "J": cv2.ellipse(region, (int(cx), int((top + bot) / 2)), (int(rx), int((bot - top) / 2)), 0, 0, 360, 1, -1)   # no straight edges
            else: cv2.rectangle(region, (int(cx - rx), int(top)), (int(cx + rx), int(bot)), 1, -1)
            lipc = basei[int(lb - 0.06 * mw), int(cx)]
            if k == "J":   # by colour: lips (sampled from the cell's own rest lips), teeth, mouth interior, tongue
                cl = cX[int(lb - 0.06 * mw), int(cx)]
                lum = c.mean(2); r_, g_, b_ = c[..., 0], c[..., 1], c[..., 2]
                lips = np.linalg.norm(c - cl, axis=2) < 0.13
                teeth = (lum > 0.72) & ((r_ - b_) < 0.25)
                inner = (r_ - g_ > 0.22) & (lum < 0.45)
                dd = (lips | teeth | inner | (np.linalg.norm(basei - lipc, axis=2) < 0.10)) & (region > 0)
            else:
                dd = ((np.abs(c - basei).sum(2) > 0.45) | (np.abs(cX - basei).sum(2) > 0.45) | (np.linalg.norm(basei - lipc, axis=2) < 0.12)) & (region > 0)
            if k == "J":   # stubble is drawn differently in every cell: stubble-coloured pixels (dark, unsaturated) never count
                for im_ in (c, cX):
                    lum = im_.mean(2); stub = (lum < 0.5) & ((im_[..., 0] - im_[..., 2]) < 0.30)
                    dd &= ~stub
                # and never near the cheek outline: keep 0.22 w inside it
                fo = np.zeros((h, w), np.uint8); cv2.fillPoly(fo, [np.array(l["oval"], np.int32)], 1)
                dd &= cv2.erode(fo, np.ones((int(0.22 * mw) | 1, int(0.22 * mw) | 1), np.uint8)) > 0
            dd = cv2.morphologyEx(dd.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
            n_, lab, st, _ = cv2.connectedComponentsWithStats(dd, 8)
            if n_ > 1:
                keep = [i for i in range(1, n_) if st[i, 4] > (0.35 if k == "J" else 0.15) * st[1:, 4].max()]
                dd = np.isin(lab, keep).astype(np.uint8)
            if k == "J":   # cover down to below the lowered lip so the base lip (moved by the jaw) never shows twice
                down = int(d + 0.12 * mw) | 1
                ker = np.zeros((2 * down + 1, 1), np.uint8); ker[down:] = 1
                dd = cv2.dilate(dd, ker, anchor=(0, down)) & (region > 0)
            if k == "M":   # the base lips are always fully replaced (no ghost lip under thin shapes)
                bx0, by0, bx1, by1 = [int(v) for v in l["lips_box"]]
                cv2.ellipse(dd, (int((bx0 + bx1) / 2), int((by0 + by1) / 2)), (int((bx1 - bx0) / 2 + 0.08 * mw), int((by1 - by0) / 2 + 0.10 * mw)), 0, 0, 360, 1, -1)
            if k == "M":   # the base's dark lip-corner marks are always replaced (they sat outside the open shapes)
                for q in (l["mouth_l"], l["mouth_r"]):
                    cv2.circle(dd, (int(q[0]), int(q[1])), int(0.09 * mw), 1, -1)
            cnts, _ = cv2.findContours(dd, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            dd = np.zeros_like(dd); cv2.drawContours(dd, cnts, -1, 1, -1)
            msk = cv2.GaussianBlur(cv2.dilate(dd, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), max(3.0, (0.07 if k == "J" else 0.04) * mw))
        # never outside the face: inside the (eroded) base face outline, never where the cell shows green
        face = np.zeros((h, w), np.float32); cv2.fillPoly(face, [np.array(l["oval"], np.int32)], 1.0)
        er = int((0.30 if k == "J" else 0.16) * mw) | 1
        face = cv2.GaussianBlur(cv2.erode(face, np.ones((er, er), np.uint8)), (0, 0), 2 if k != "J" else 7)
        cg = (c[..., 1] - np.maximum(c[..., 0], c[..., 2])) > 0.15
        msk *= face * (1 - cv2.GaussianBlur(cv2.dilate(cg.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 2))
        if k == "J":                                    # hard top edge under the moustache
            yy = np.arange(h)[:, None].astype(np.float32); msk *= np.clip((yy - top) / 2.0, 0, 1)
        if k == "B":
            b = B.pic(BASE[k])[..., :3] * 255; sat = b.max(2) - b.min(2)
            mous = ((b.min(2) > 150) & (sat < 70)).astype(np.float32); msk *= 1 - cv2.GaussianBlur(mous, (0, 0), 1.2)
        # skin colour offset on a ring round the patch (skin only)
        base = B.pic(BASE[k])[..., :3]
        ring = ((cv2.dilate((msk > 0.05).astype(np.uint8), np.ones((21, 21), np.uint8)) > 0) & (msk < 0.05))
        core = base[msk > 0.5]; skin = np.median(core.reshape(-1, 3), 0) if len(core) else base.reshape(-1, 3).mean(0)
        ring &= (np.linalg.norm(base - skin, axis=2) < 0.2) & (np.linalg.norm(c - skin, axis=2) < 0.2)
        off = (base[ring] - c[ring]).mean(0) if ring.sum() > 20 else np.zeros(3)
        _PM[key] = (msk[..., None], np.clip(c + off, 0, 1))
    msk, cc = _PM[key]
    # the patch's lower lip sits at the shape's own drop; follow the smoothed jaw for the remainder
    if abs(jaw - d) > 0.5:
        lower = jaw_warp(np.dstack([cc, msk]), k, jaw - d)          # the patch's lower lip rides with the jaw
        cc2, msk2 = lower[..., :3], lower[..., 3:4]
    else: cc2, msk2 = cc, msk
    out = img.copy(); out[..., :3] = img[..., :3] * (1 - msk2) + cc2 * msk2 * img[..., 3:4]
    return out

_EP = {}
def eye_patch(img, k, name):
    key = (k, name)
    if key not in _EP:
        pth = f"{OV2}/{k}_eye_{name}.png"
        if not os.path.exists(pth): pth = f"{OV2}/{k}_eye_open.png"
        c = cv2.imread(pth)[:, :, ::-1].astype(np.float32) / 255
        l = B.LM[BASE[k]]; h, w = c.shape[:2]; msk = np.zeros((h, w), np.float32)
        for e, b in (("eye_l", "brow_l"), ("eye_r", "brow_r")):
            x0, y0, x1, y1 = l[e]; ew, eh = x1 - x0, y1 - y0
            top = max(l[b][3] + 0.25 * eh, y0 - 0.9 * eh)          # never reaches the brow
            if k == "J": top = min(top, y0 - 0.45 * eh)   # Jax's brow box overlaps the lid: the mask must clear the base iris top
            cv2.ellipse(msk, (int((x0 + x1) / 2), int((top + y1 + 0.6 * eh) / 2)), (int(ew * 0.72), int((y1 + 0.6 * eh - top) / 2)), 0, 0, 360, 1.0, -1)
        msk = cv2.GaussianBlur(msk, (0, 0), 2.0)
        basei = B.pic(BASE[k])[..., :3]
        ring = ((cv2.dilate((msk > 0.05).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0) & (msk < 0.05))
        core = basei[msk > 0.5]; skin = np.median(core.reshape(-1, 3), 0)
        ring &= (np.linalg.norm(basei - skin, axis=2) < 0.18) & (np.linalg.norm(c - skin, axis=2) < 0.18)
        off = (basei[ring] - c[ring]).mean(0) if ring.sum() > 20 else np.zeros(3)
        _EP[key] = (msk[..., None], np.clip(c + off, 0, 1))
    msk, cc = _EP[key]
    out = img.copy(); out[..., :3] = img[..., :3] * (1 - msk) + cc * msk * img[..., 3:4]
    if k == "M" and name in ("closed", "near", "Lnear"): out = closed_lids(out, k)
    return out
_CL = {}
def closed_lids(img, k):
    """a drawn closed eyelid over each socket: lid in her skin tone, a hint of crease, the lash line curve with
    the liner wing and a few lashes; same place and size as the open eye"""
    if k not in _CL:
        import skia
        l = B.LM[BASE[k]]; basei = B.pic(BASE[k]); h, w = basei.shape[:2]
        surf = skia.Surface(w, h); cv = surf.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
        for e, side in (("eye_l", -1), ("eye_r", 1)):
            x0, y0, x1, y1 = l[e]; ew, eh = x1 - x0, y1 - y0; cxe = (x0 + x1) / 2
            sk = basei[int(y0 - 0.5 * eh), int(cxe), :3]; sk2 = basei[int(y1 + 0.6 * eh), int(cxe), :3]
            skin = skia.Color(*[int(v * 255) for v in (sk + sk2) / 2])
            lid = skia.Path(); lid.addOval(skia.Rect(x0 - 0.12 * ew, y0 - 0.55 * eh, x1 + 0.12 * ew, y1 + 0.35 * eh))
            cv.drawPath(lid, skia.Paint(AntiAlias=True, Color=skin))
            shade = skia.Color(int(sk[0] * 200), int(sk[1] * 170), int(sk[2] * 160), 120)
            cr = skia.Path(); cr.moveTo(x0, y0 - 0.05 * eh); cr.quadTo(cxe, y0 - 0.55 * eh, x1, y0 - 0.05 * eh)
            cv.drawPath(cr, skia.Paint(AntiAlias=True, Color=shade, Style=skia.Paint.kStroke_Style, StrokeWidth=max(2, 0.05 * ew), StrokeCap=skia.Paint.kRound_Cap))
            ly = y0 + 0.62 * eh
            ink = skia.Paint(AntiAlias=True, Color=skia.Color(25, 15, 15), Style=skia.Paint.kStroke_Style, StrokeWidth=max(3, 0.075 * ew), StrokeCap=skia.Paint.kRound_Cap)
            ln = skia.Path(); ln.moveTo(x0 - 0.05 * ew, ly - 0.15 * eh); ln.quadTo(cxe, ly + 0.45 * eh, x1 + 0.05 * ew, ly - 0.15 * eh)
            # liner wing on the outer corner
            ox_ = x1 if side > 0 else x0; ln.moveTo(ox_ + 0.04 * ew * side, ly - 0.15 * eh); ln.lineTo(ox_ + 0.22 * ew * side, ly - 0.45 * eh)
            cv.drawPath(ln, ink)
            thin = skia.Paint(AntiAlias=True, Color=skia.Color(25, 15, 15), Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, 0.03 * ew), StrokeCap=skia.Paint.kRound_Cap)
            for i in range(5):
                u = 0.25 + i * 0.13; px = x0 + u * ew; py = ly - 0.15 * eh + 0.6 * eh * 4 * u * (1 - u) * 0.75
                cv.drawLine(px, py, px + 0.05 * ew * side, py + 0.22 * eh, thin)
        a = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
        _CL[k] = a
    a = _CL[k]; out = img.copy()
    out[..., :3] = img[..., :3] * (1 - a[..., 3:4]) + a[..., :3] * a[..., 3:4] * img[..., 3:4]
    return out

def char(sh, t):
    k = sh["k"]; base = BASE[k]; p = pose(sh, t)
    img = B.pic(base).copy()
    m = mouth(sh, t)
    if k in "MJ": img = eye_patch(img, k, eye_state(sh, t))   # eyeballs + lids only; brows stay the base drawing
    else:
        o = ovl(k, eye_state(sh, t))
        if o is not None:
            a = o[..., 3:4]; img[..., :3] = img[..., :3] * (1 - a) + o[..., :3] * img[..., 3:4]
    jaw = jaw_at(sh, t)
    img = jaw_warp(img, k, jaw)                          # base jaw/chin/stubble, vertical only
    img = mouth_patch(img, k, m, jaw)                    # lips + opening only, midline-locked
    CANVAS[0] = img
    if k == "B":
        img = moustache_warp(img, m)
        if sh.get("arm"):
            out, Tm = baron_pose(t, img, None); return out, base, Tm
    if k == "M" and sh["gest"] and sh["gest"][0][1] == "ARM" and t < sh["gest"][1][0]:
        out, Tm = baron_pose(t, img, None, "M"); return out, base, Tm
    if p == base: return img, base, np.float64([[1, 0, 0], [0, 1, 0]])
    Tm = T(base, p)
    pim = B.pic(p).copy()
    if p == "BG2_finger": pim = finger_warp(pim, finger_angle(t))
    face = cv2.warpAffine(img, Tm, (pim.shape[1], pim.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    head_lock(pim, base, p, Tm); wb, hm = _HM[(base, p)]
    out = pim * (1 - hm) + face * hm
    return out, base, Tm
_PL = {}
def plate_img(t, w_px, ox, oy, gain=1.25, speed=1.0):
    if "p" not in _PL: _PL["p"] = B.Plate(f"{S}/toon/plates/window.mp4")
    f = SM.plate_frame(_PL["p"], t, FPS, 0.5); s = w_px / f.shape[1]
    return np.clip(cv2.warpAffine(f, np.float64([[s, 0, ox], [0, s, oy]]), (W, H), flags=cv2.INTER_LINEAR) * gain, 0, 1)
B.plate_img = plate_img
import skia
from rig import col, P
def frame(t):
    sh = [s for s in SHOTS if s["t0"] <= t < s["t1"]][0]; k = sh["k"]
    u = ease("io", (t - sh["t0"]) / (sh["t1"] - sh["t0"])); z = 1.0 + 0.035 * u
    if k == "B": bg = B.rim_plate(t, 1.15, 2.0)
    else:
        mk = B.MARK["S5_wide2"]; kk = W / 1672
        cx, cy = [v * kk for v in mk["cu_bg_mira" if k == "M" else "cu_bg_jax"]]
        bg, _, _, _ = B.set_bg("S5_wide2", t, (cx + 30 * u, cy, 2.2 * z)); bg = cv2.GaussianBlur(bg, (0, 0), 3.0)
    img, base, Tm = char(sh, t)
    c, fh = B.face_geo(base); s = sh["scale"] / fh * z
    held = 0.35 if pose(sh, t) != base else 1.0          # gesture drawings: the head nod must not drag the hands
    tilt = (0.5 * math.sin(t * 2 * math.pi / 5.5 + sh["t0"]) + SM.stress_nod(env_at, t, 1.6)) * held
    nod = 1.6 * SM.stress_nod(env_at, t, 1.0) * held
    a = math.radians(tilt); cs, sn = math.cos(a) * s, math.sin(a) * s
    A = np.array([[cs, -sn, 0], [sn, cs, 0]], np.float64); A[:, 2] = np.array([sh["x"], sh["y"] + nod]) - A[:, :2] @ np.array(c)
    M = (np.vstack([A, [0, 0, 1]]) @ np.vstack([cv2.invertAffineTransform(Tm), [0, 0, 1]]))[:2]
    lay = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    o = B.finish(B.over(bg, B.rim(lay, 0.45, 4, (-1, -1) if k == "B" else (1, -1))), t)
    L = sh["line"]
    if L["start"] - 0.05 <= t < L["start"] + L["dur"] + 0.25:
        sf_ = skia.Surface(W, H); cv = sf_.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
        fnt = skia.Font(skia.Typeface("DejaVu Sans"), 30); tw = fnt.measureText(L["text"])
        cv.drawString(L["text"], (W - tw) / 2, H - 40, fnt, P(col("#000000", 220), 6)); cv.drawString(L["text"], (W - tw) / 2, H - 40, fnt, P(col("#ffffff")))
        aa = sf_.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al = aa[..., 3:4] / 255
        o = (o * (1 - al) + aa[..., :3] * al).astype(np.uint8)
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
    SR = 48000; mix = np.zeros((int(DUR * SR), 2))
    for L in LINES:
        a, sr = sf.read(L["src"], always_2d=True)
        if a.shape[1] == 1: a = np.repeat(a, 2, 1)
        s0 = int(L["start"] * SR); mix[s0:s0 + len(a)] += a[:len(mix) - s0]
    import pyloudnorm as pl
    mix *= 10 ** ((-16 - pl.Meter(SR).integrated_loudness(mix)) / 20); mix = np.clip(mix, -0.89, 0.89)
    sf.write(f"{OUT}/dialogue.wav", mix.astype(np.float32), SR)
    print("done")
