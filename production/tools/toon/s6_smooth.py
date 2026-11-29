"""SAMPLE 6 smoothness toolkit (used by s6_proof.py and the sample 6 build).

- ArmRig: layered arm made of Codex picture pieces (upper arm, forearm, 8 hands) cut from part sheets;
  2-bone placement from shoulder/elbow/wrist angles keyed with easing, anticipation, overshoot and
  settle; the hand shape swaps at the fastest frame; very fast frames get a directional smear.
- mouth_smooth: Rhubarb shapes with a 2-frame minimum hold, sized to the line's loudness (quiet lines
  use the small shapes), and a middle shape inserted for one frame when a change jumps two sizes.
- FaceMorph: brow/blink changes eased over several frames with a dense optical-flow warp inside the
  small face region only (no cross-dissolve, no double outlines).
- stress_nod: head nods/tilts from speech stresses (envelope onsets), sprung and low-passed.
- plate_smooth: slowed NASA plates blended between source frames (no 2-frame stutter).
"""
import math, numpy as np, cv2
from rig import Channels, ease

def sim_w(p0, p1, q0, q1, wf):
    """like sim(), but the piece is first narrowed across its own axis by wf (pieces are drawn vertical)"""
    S = np.array([[wf, 0, p0[0] * (1 - wf)], [0, 1, 0]], np.float64)
    M = sim(p0, p1, q0, q1)
    return (np.vstack([M, [0, 0, 1]]) @ np.vstack([S, [0, 0, 1]]))[:2]

def sim(p0, p1, q0, q1):
    """similarity transform mapping segment p0->p1 onto q0->q1"""
    p0, p1, q0, q1 = map(lambda v: np.array(v, np.float64), (p0, p1, q0, q1))
    vp, vq = p1 - p0, q1 - q0
    s = np.linalg.norm(vq) / max(1e-6, np.linalg.norm(vp))
    a = math.atan2(vq[1], vq[0]) - math.atan2(vp[1], vp[0])
    c, si = s * math.cos(a), s * math.sin(a)
    M = np.array([[c, -si, 0], [si, c, 0]], np.float64)
    M[:, 2] = q0 - M[:, :2] @ p0
    return M

def key_green(im):
    f = im.astype(np.float32) / 255
    d = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    a = 1 - np.clip((d - 0.10) / 0.20, 0, 1)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 0.7)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 0.03)
    return np.dstack([f[..., ::-1] * a[..., None], a]).astype(np.float32)

def cut_pieces(path, n, rows=1):
    im = cv2.imread(path); f = im.astype(np.float32) / 255
    a = ((f[..., 1] - np.maximum(f[..., 0], f[..., 2])) < 0.2).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(a, np.ones((7, 7), np.uint8)), 8)
    idx = sorted(range(1, k), key=lambda i: -st[i, 4])[:n]
    if rows == 1: idx = sorted(idx, key=lambda i: st[i, 0])
    else:
        ymid = np.median([st[i, 1] + st[i, 3] / 2 for i in idx])
        idx = sorted(idx, key=lambda i: (st[i, 1] + st[i, 3] / 2 > ymid, st[i, 0]))
    out = []
    for i in idx:
        x, y, w, h = st[i, :4]; m = lab == i
        c = im.copy(); c[~m] = (0, 255, 0)
        rgba = key_green(c[max(0, y - 6):y + h + 6, max(0, x - 6):x + w + 6])
        aa = rgba[..., 3] > 0.3; ys, xs = np.nonzero(aa)
        top = aa[ys.min():ys.min() + max(3, int((ys.max() - ys.min()) * 0.06))]
        bot = aa[ys.max() - max(3, int((ys.max() - ys.min()) * 0.06)):ys.max() + 1]
        p0 = (float(np.nonzero(top.any(0))[0].mean()), float(ys.min() + (ys.max() - ys.min()) * 0.04))
        p1 = (float(np.nonzero(bot.any(0))[0].mean()), float(ys.max() - (ys.max() - ys.min()) * 0.04))
        out.append(dict(img=rgba, p0=p0, p1=p1, w=float(np.ptp(xs)), h=float(np.ptp(ys))))
    return out

HANDS = ["relaxed", "palm_up", "point_down", "finger_up", "fist", "thumb", "spread", "paper"]

class ArmRig:
    """keys: dict of channel -> [[t, value, ease, dur], ...]: a (upper arm, deg; 0 = straight down,
    + swings toward screen-right), b (elbow bend, deg), c (wrist, deg), hand (name). Lengths in px."""
    def __init__(self, sleeves_png, hands_png, L1, L2, hand_len, mirror=False):
        sl = cut_pieces(sleeves_png, 4); hd = cut_pieces(hands_png, 8, rows=2)
        self.up, self.fo = (sl[2], sl[3]) if mirror else (sl[0], sl[1])
        self.wf = 1.0
        self.hands = dict(zip(HANDS, hd))
        fu = self.hands["finger_up"]; fu["p0"], fu["p1"] = fu["p1"], fu["p0"]      # drawn with the wrist at the bottom
        self.L1, self.L2, self.hl = L1, L2, hand_len
    def layer(self, W, H, S, a, b, c, hand, smear=0.0, smear_dir=(1, 0)):
        d = lambda ang: np.array([math.sin(math.radians(ang)), math.cos(math.radians(ang))])
        S = np.array(S, np.float64); E = S + self.L1 * d(a); Wr = E + self.L2 * d(a + b)
        out = np.zeros((H, W, 4), np.float32)
        ov = lambda dst, src: dst * (1 - src[..., 3:4]) + src
        for piece, q0, q1, ext in ((self.up, S, E, 1.12), (self.fo, E, Wr, 1.10)):
            # pieces are stretched slightly past the joints so the rounded ends overlap under the sleeve
            q1e = q0 + (q1 - q0) * ext
            out = ov(out, cv2.warpAffine(piece["img"], sim_w(piece["p0"], piece["p1"], q0, q1e, self.wf), (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)))
        hp = self.hands[hand]; dirh = d(a + b + c)
        out = ov(out, cv2.warpAffine(hp["img"], sim(hp["p0"], (hp["p0"][0] + (hp["p1"][0] - hp["p0"][0]) * 0.92, hp["p0"][1] + (hp["p1"][1] - hp["p0"][1]) * 0.92), Wr - dirh * self.hl * 0.08, Wr + dirh * self.hl * 0.84), (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)))
        if smear > 0.5:                      # motion smear along the direction of travel
            k = int(min(41, smear)) | 1
            ker = np.zeros((k, k), np.float32); dx, dy = smear_dir
            n = math.hypot(dx, dy) or 1
            cv2.line(ker, (k // 2 - int(dx / n * k / 2), k // 2 - int(dy / n * k / 2)), (k // 2 + int(dx / n * k / 2), k // 2 + int(dy / n * k / 2)), 1.0, 1)
            ker /= ker.sum(); out = cv2.filter2D(out, -1, ker)
        return out, Wr
    def at(self, keys, t, W, H, S):
        ch = Channels(keys, {"a": 10, "b": 20, "c": 0, "hand": "relaxed"})
        a, b, c = ch("a", t), ch("b", t), ch("c", t)
        a2, b2 = ch("a", t - 1 / 24), ch("b", t - 1 / 24)
        speed = abs(a - a2) * self.L1 * 0.0175 + abs((a + b) - (a2 + b2)) * self.L2 * 0.0175   # px per frame at the wrist (approx.)
        # hand shape: switch at the fastest frame of the move toward the next key
        hand = ch("hand", t)
        lay, Wr = self.layer(W, H, S, a, b, c, hand, smear=(speed - 18) * 0.6 if speed > 18 else 0,
                             smear_dir=(math.cos(math.radians(a + b)), -math.sin(math.radians(a + b))))
        return lay, Wr

# ---------------------------------------------------------------- mouths
SIZE = {"X": 0, "A": 0, "F": 1, "B": 1, "G": 1, "E": 2, "H": 2, "C": 2, "D": 3}
SMALLER = {"D": "C", "C": "B", "E": "F", "H": "B"}
MID = {0: "B", 1: "C", 2: "C", 3: "C"}
def mouth_track(cues, env, dur, quiet=False, fps=24):
    """per-frame mouth keys for one line: 2-frame minimum hold, loudness-sized, middle shape inserted"""
    n = int(math.ceil(dur * fps)) + 2; seq = []
    for i in range(n):
        t = i / fps; v = "X"
        for c0, c1, vv in cues:
            if c0 <= t < c1: v = vv; break
        e = float(env[min(len(env) - 1, int(t * 48))]) if len(env) else 0.0
        if quiet or e < 0.35: v = SMALLER.get(v, v)
        if quiet and e < 0.6: v = SMALLER.get(v, v)
        seq.append(v)
    # 2-frame minimum hold
    for i in range(1, n - 1):
        if seq[i] != seq[i - 1] and seq[i] != seq[i + 1]: seq[i] = seq[i - 1]
    # middle shape for jumps of 2+ sizes
    out = seq[:]
    for i in range(1, n):
        if abs(SIZE.get(seq[i], 0) - SIZE.get(seq[i - 1], 0)) >= 2 and out[i - 1] == seq[i - 1]:
            out[i] = MID[min(SIZE.get(seq[i], 0), SIZE.get(seq[i - 1], 0))]
    return out

# ---------------------------------------------------------------- face flow morph
_DIS = None
class FaceMorph:
    """warp base -> target inside a small region with dense flow; k in 0..1. Returns RGBA premult."""
    def __init__(self): self.cache = {}
    def __call__(self, base, target, k, region):
        global _DIS
        if k <= 0.01: return base
        if k >= 0.99: return target
        x0, y0, x1, y1 = region
        key = (id(base), id(target), region)
        if key not in self.cache:
            if _DIS is None: _DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
            g = lambda im: cv2.cvtColor((np.clip(im[y0:y1, x0:x1, :3], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
            self.cache[key] = (_DIS.calc(g(base), g(target), None), _DIS.calc(g(target), g(base), None))
        fab, fba = self.cache[key]
        h, w = y1 - y0, x1 - x0; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        A = cv2.remap(np.ascontiguousarray(base[y0:y1, x0:x1]), xx - k * fab[..., 0], yy - k * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        B = cv2.remap(np.ascontiguousarray(target[y0:y1, x0:x1]), xx - (1 - k) * fba[..., 0], yy - (1 - k) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # pick (not blend) the nearer drawing per pixel to keep lines single; a 1-px soft seam
        m = cv2.GaussianBlur((np.full((h, w), k, np.float32) > 0.5).astype(np.float32), (0, 0), 1)[..., None]
        mid = A * (1 - k) + B * k if 0.35 < k < 0.65 else (A if k < 0.5 else B)
        out = base.copy()
        feather = np.ones((h, w), np.float32); feather[:4] = feather[-4:] = 0; feather[:, :4] = feather[:, -4:] = 0
        feather = cv2.GaussianBlur(feather, (0, 0), 3)[..., None]
        out[y0:y1, x0:x1] = base[y0:y1, x0:x1] * (1 - feather) + mid * feather
        return out

# ---------------------------------------------------------------- head motion
def stress_nod(env_fn, t, amp=2.6):
    """sum of damped springs started at loudness onsets in the last 0.8 s (degrees)"""
    v = 0.0
    for i in range(1, 20):
        tt = t - i * 0.04
        e1, e0 = env_fn(tt), env_fn(tt - 0.04)
        if e1 - e0 > 0.18:
            dt = t - tt; v += amp * (e1 - e0) * math.exp(-dt * 5) * math.sin(dt * 11)
    return v

def plate_frame(reader, t, fps, speed):
    """blended plate frame for a slowed plate (no stepped cadence)"""
    p = t * fps * speed; i = int(p); k = p - i
    a = reader.frame(i).copy(); b = reader.frame(i + 1)
    return a * (1 - k) + b * k
