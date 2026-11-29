#!/usr/bin/env python3
"""SAMPLE 6 stage A proof: two sample-5 passages rebuilt with the smoothness toolkit (s6_smooth.py),
on their existing audio and timing. usage: s6_proof.py OUTDIR [--still T ...]
Passage 1: 16.461-24.445 (two-shot + Mira/Jax/Mira close-ups). Passage 2: 132.4-138.2 (Baron's
"there and back" gestures with the tale drawn in the sky, then Jax's laugh)."""
import json, math, os, sys, subprocess, time
import numpy as np, cv2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
_args = sys.argv[:]
sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s5_build as B
import s6_smooth as SM
from rig import Channels, ease, noise1
sys.argv = _args
W, H, FPS = B.W, B.H, B.FPS
S, CX, FACES = B.S, B.CX, B.FACES
LM = B.LM
PASS = [(16.461, 24.445), (132.4, 138.2)]
QUIET = {"3-06", "3-20", "21-22", "21-26", "21-28"}

def ov4(dst, src): return dst * (1 - src[..., 3:4]) + src
# ---------------------------------------------------------------- plate without stutter
_PL = {}
def plate_img(t, w_px, ox, oy, gain=1.25, speed=1.0):
    if "p" not in _PL: _PL["p"] = B.Plate(f"{S}/toon/plates/window.mp4")
    f = SM.plate_frame(_PL["p"], t, FPS, speed); s = w_px / f.shape[1]
    return np.clip(cv2.warpAffine(f, np.float64([[s, 0, ox], [0, s, oy]]), (W, H), flags=cv2.INTER_LINEAR) * gain, 0, 1)
B.plate_img = plate_img

# ---------------------------------------------------------------- faces
TRACK = {}
def mouth_key(who, t):
    l = B.speaking(who, t)
    if not l: return "X"
    if l["id"] not in TRACK:
        TRACK[l["id"]] = SM.mouth_track(B.CUES[l["id"]], B.ENV[l["id"]], l["dur"], quiet=l["id"] in QUIET)
    tr = TRACK[l["id"]]; v = tr[min(len(tr) - 1, max(0, int((t - l["start_s"]) * FPS)))]
    if who == "baron": v = B.BMAP.get(v, "C")
    if not B.CUES[l["id"]]: v = B.mouth(who, t)[0]
    return v
def env_at(who, t):
    l = B.speaking(who, t)
    if not l: return 0.0
    e = B.ENV[l["id"]]; return float(e[min(len(e) - 1, max(0, int((t - l["start_s"]) * 48)))])
MORPH = SM.FaceMorph()
def box(base, keys, pad):
    l = LM[base]; xs = [l[k][0] for k in keys] + [l[k][2] for k in keys]; ys = [l[k][1] for k in keys] + [l[k][3] for k in keys]
    im = B.pic(base); h, w = im.shape[:2]
    p = pad * (max(xs) - min(xs))
    return (max(0, int(min(xs) - p)), max(0, int(min(ys) - p)), min(w, int(max(xs) + p)), min(h, int(max(ys) + p * 0.6)))
def blink_k(t, seed):
    import random
    rng = random.Random(seed); bt = rng.uniform(0.5, 2.0)
    while bt < t + 1:
        d = t - bt
        if 0 <= d < 0.21: return [0.5, 1.0, 1.0, 0.5, 0.0][min(4, int(d * FPS))]   # close on 1, hold 2, open on 1
        bt += rng.uniform(2.6, 4.8)
    return 0.0
def head2(base, who, t, brows=(), seed=1, src=None):
    """face set with smoothed mouth, eased brows and blinks (flow-warped in the eye/brow region)"""
    src = src or base
    X = B.face(src, "X")
    m = mouth_key(who, t)
    img = (B.face(src, m) if B.face(src, m) is not None else X).copy()
    if base in LM and "brow_l" in LM[base]:
        reg = box(base, ["brow_l", "brow_r", "eye_l", "eye_r"], 0.25)
        cur = X
        for k, amt in brows:
            tgt = B.face(src, k)
            if tgt is not None and amt > 0.01:
                cur = MORPH(cur, tgt, min(1.0, amt), reg)
        bk = blink_k(t, seed); tb = B.face(src, "blink")
        if bk > 0 and tb is not None: cur = MORPH(cur, tb, bk, box(base, ["eye_l", "eye_r"], 0.35))
        x0, y0, x1, y1 = reg; img[y0:y1, x0:x1] = cur[y0:y1, x0:x1]
    return img
def eased(keys, t):
    """[(t, value)] -> value eased in-out over 0.3 s around each key"""
    v = keys[0][1]
    for i in range(1, len(keys)):
        t0, v0 = keys[i - 1]; t1, v1 = keys[i]
        if t >= t1: v = v1
        elif t > t1 - 0.3: v = v0 + (v1 - v0) * ease("io", (t - (t1 - 0.3)) / 0.3)
    return v

# ---------------------------------------------------------------- rigs
RJ = SM.ArmRig(f"{CX}/R_jax_sleeves.png", f"{CX}/R_jax_hands.png", 1, 1, 1)
RM = SM.ArmRig(f"{CX}/R_mira_sleeves.png", f"{CX}/R_mira_hands.png", 1, 1, 1)
RB = SM.ArmRig(f"{CX}/R_baron_sleeves.png", f"{CX}/R_baron_hands.png", 1, 1, 1)
def arm(rig, keys, t, S0, L1, L2, hl, scale_w=1.0):
    rig.L1, rig.L2, rig.hl = L1, L2, hl
    return rig.at(keys, t, W, H, S0)[0]

# ---------------------------------------------------------------- passage 1
def p1_two(t):
    sh = B.shot_at(t); cx, cy, z = 1090 + 12 * ease("io", (t - 16.461) / 1.94), 400, 1.45 + 0.07 * ease("io", (t - 16.461) / 1.94)
    img, fgw, fgi, M = B.set_bg("S5_wide2", t, (cx, cy, z))
    mk = B.MARK["S5_wide2"]; k = W / 1672
    mx, my = [v * k for v in mk["mira_head"]]
    im = head2("Mk_over", "mira", t, seed=8)
    img = B.over(img, B.rim(B.char_layer("Mk_over", im, (mx, my), mk["mira_face_h"] * k, t, 8, M), 0.4))
    img = img * (1 - fgw) + fgi * fgw
    jx, jy = [v * k for v in mk["jax_head_two"]]
    # Jax: body without the free arm + the face set of the full pose, plus the arm rig in picture space
    body = B.pic("Jk_elbow_noarm").copy()
    face = head2("Jk_elbow", "jax", t, seed=5, brows=[("brow_up", eased([(0, 0.0), (16.8, 0.6), (17.9, 0.2)], t))] if B.face("Jk_elbow", "brow_up") is not None else ())
    fx0, fy0, fx1, fy1 = box("Jk_elbow", ["brow_l", "brow_r", "eye_l", "eye_r"], 1.2)
    fy1 = int(LM["Jk_elbow"]["chin"][1] + 30)
    body[fy0:fy1, fx0:fx1] = face[fy0:fy1, fx0:fx1]
    sx, sy = ARM["jax_two"]["shoulder"]; L = ARM["jax_two"]["len"]
    keys = {"a": [[0, 14], [16.62, 8, "io", 0.15], [16.98, 62, "back", 0.36], [17.6, 58, "io", 0.5], [17.82, 80, "back", 0.22], [18.25, 64, "io", 0.35]],
            "b": [[0, 8], [16.62, 12, "io", 0.15], [16.98, 55, "back", 0.36], [17.82, 40, "back", 0.22], [18.25, 50, "io", 0.35]],
            "c": [[0, 0], [16.98, -30, "io", 0.3], [17.82, -10, "io", 0.2]],
            "hand": [[0, "relaxed"], [16.82, "palm_up", "step"], [17.72, "spread", "step"], [18.1, "palm_up", "step"]]}
    a = arm_layer_pic(RJ, keys, t, body.shape, (sx, sy), L)
    body = ov4(body, a) if ARM["jax_two"]["front"] else ov4(a, body)
    lay = B.char_layer("Jk_elbow_noarm", body, (jx, jy), mk["mira_face_h"] * k * 1.05, t, 5, M)
    return B.over(img, B.rim(lay))
def arm_layer_pic(rig, keys, t, shape, S0, L):
    rig.L1, rig.L2, rig.hl = L * 0.48, L * 0.44, L * 0.36; rig.wf = 0.62
    hh, ww = shape[:2]
    lay, _ = rig.at(keys, t, ww, hh, S0)
    return lay
def cu2(t, who, base, x, brows=(), arm_fn=None, push=(1.0, 1.03), t0=0, t1=1):
    mk = B.MARK["S5_wide2"]; k = W / 1672
    cx, cy = [v * k for v in mk["cu_bg_mira" if who == "mira" else "cu_bg_jax"]]
    u = ease("io", (t - t0) / max(0.1, t1 - t0)); zz = push[0] + (push[1] - push[0]) * u
    img, _, _, _ = B.set_bg("S5_wide2", t, (cx, cy, 2.2 * zz)); img = cv2.GaussianBlur(img, (0, 0), 3.0)
    face = head2(base, who, t, brows=brows, seed=5 if who == "jax" else 8)
    c, fh = B.face_geo(base); s = 330 / fh * zz
    tilt = 0.6 * noise1(t, 4, 0.2) + SM.stress_nod(lambda tt: env_at(who, tt), t, 2.2)
    lay = B.place(face, s, c, (x, 470 + 1.5 * SM.stress_nod(lambda tt: env_at(who, tt), t, 3.0)), rot=tilt, sy=s * (1 + 0.006 * math.sin(t * 2 * math.pi / 3.2)))
    img = B.over(img, B.rim(lay, 0.45, 4))
    if arm_fn: img = B.over(img, arm_fn(t))
    return img
def p1(t):
    if t < 18.401: return p1_two(t)
    if t < 20.487:   # Mira: "You don't have an aunt." quiet, a slow frown eased in, slight push
        return cu2(t, "mira", "M5_cu", 1160, brows=[("brow_frown", 0.55 * ease("io", (t - 18.55) / 0.4))], push=(1.0, 1.04), t0=18.401, t1=20.487)
    if t < 21.907:   # Jax: "You don't know that." wounded point, the hand rises into frame
        keys = {"a": [[0, 178], [20.6, 182, "io", 0.12], [20.86, 152, "back", 0.26], [21.2, 156, "io", 0.25], [21.3, 150, "back", 0.12], [21.75, 165, "io", 0.4]],
                "b": [[0, -20], [20.86, -62, "back", 0.26], [21.3, -58, "back", 0.12], [21.75, -40, "io", 0.4]],
                "c": [[0, 0], [20.86, 0]], "hand": [[0, "relaxed"], [20.74, "point_down", "step"]],
                "dy": [[0, 650], [20.6, 680, "io", 0.12], [20.86, 0, "back", 0.26], [21.75, 120, "io", 0.4]]}
        fn = lambda tt: arm_screen(RJ, keys, tt, (980, 1300), 900)
        return cu2(t, "jax", "J5_cu", 760, brows=[("brow_up", 0.8 * ease("io", (t - 20.6) / 0.3))], arm_fn=fn, push=(1.0, 1.03), t0=20.487, t1=21.907)
    keys = {"a": [[0, -175], [22.15, -178, "io", 0.12], [22.45, -140, "back", 0.32], [23.4, -138, "io", 0.6], [23.85, -144, "io", 0.2], [24.0, -138, "back", 0.15]],
            "b": [[0, -10], [22.45, -25, "back", 0.32]], "c": [[0, 0], [23.85, -12, "io", 0.2], [24.0, 0, "back", 0.15]],
            "hand": [[0, "paper"]], "dy": [[0, 650], [22.15, 680, "io", 0.12], [22.45, 0, "back", 0.32]]}
    fn = lambda tt: arm_screen(RM, keys, tt, (1000, 1300), 760, wf=0.85)
    return cu2(t, "mira", "M5_cu", 1160, brows=[("brow_skeptic", 0.6 * ease("io", (t - 22.6) / 0.4))], arm_fn=fn, push=(1.0, 1.035), t0=21.907, t1=24.445)
def arm_screen(rig, keys, t, S0, L, wf=0.7):
    """arm whose shoulder sits below the frame; channel 'dy' lowers the whole arm out of shot at rest,
    so the hand rises INTO frame on an eased arc rather than sweeping round from the side"""
    rig.L1, rig.L2, rig.hl = L * 0.48, L * 0.44, L * 0.36; rig.wf = wf
    dy = Channels(keys, {"dy": 0})("dy", t)
    return rig.at(keys, t, W, H, (S0[0], S0[1] + dy))[0]

# ---------------------------------------------------------------- passage 2
TALE = {}
def tale_layer(t):
    """the Baron's tale drawn across the black sky beside the real Earth (engraving cut-outs, warm ink)"""
    if not TALE:
        for n in ("CW_ride", "CW_land", "CW_ball"): TALE[n] = B.pic(n)
    lay = np.zeros((H, W, 4), np.float32)
    u1 = ease("io", (t - 133.6) / 1.1); u2 = ease("io", (t - 134.75) / 1.3)
    if t < 134.75:
        x = 160 + 520 * u1; y = 260 - 90 * math.sin(math.pi * u1); im = TALE["CW_ride"]; flip = False
    else:
        x = 680 - 520 * u2; y = 260 - 70 * math.sin(math.pi * u2); im = TALE["CW_land"]; flip = False
    l = B.place(im, 0.5, (im.shape[1] / 2, im.shape[0] / 2), (x, y), rot=3 * math.sin(t * 3))
    trail = np.zeros((H, W), np.float32)
    for i in range(12):
        tt = t - i * 0.06
        if tt < 133.6: break
        xx = (160 + 520 * ease("io", (tt - 133.6) / 1.1)) if tt < 134.75 else (680 - 520 * ease("io", (tt - 134.75) / 1.3))
        cv2.circle(trail, (int(xx), int(260 + 70)), 10 + i * 2, 0.5 * (1 - i / 12), -1)
    trail = cv2.GaussianBlur(trail, (0, 0), 6)
    lay = ov4(lay, np.dstack([np.repeat(trail[..., None], 3, 2) * np.array([0.9, 0.85, 0.75]), trail]))
    lay = ov4(lay, l)
    fade = min(1.0, max(0.0, (t - 133.4) / 0.4)) * min(1.0, max(0.0, (136.3 - t) / 0.3))
    return lay * 0.85 * fade
def p2_baron(t):
    img = B.rim_plate(t, 1.15, 2.0)
    img = B.over(img, tale_layer(t))
    keys = {"a": [[0, 178], [133.5, 182, "io", 0.15], [133.95, 160, "back", 0.4], [134.5, 156, "io", 0.4], [134.62, 160, "io", 0.1], [135.15, 128, "back", 0.45], [135.7, 124, "io", 0.4], [136.3, 175, "io", 0.5]],
            "b": [[0, -10], [133.95, -30, "back", 0.4], [135.15, -70, "back", 0.45], [136.3, -10, "io", 0.5]],
            "c": [[0, 0]], "hand": [[0, "relaxed"], [133.78, "finger_up", "step"], [134.9, "palm_up", "step"], [136.0, "relaxed", "step"]],
            "dy": [[0, 650], [133.5, 680, "io", 0.15], [133.95, 0, "back", 0.4], [136.3, 650, "io", 0.5]]}
    dx, dy = B.drift(t, 3, 5)
    face = head2("BS_cu", "baron", t, seed=6)
    c, fh = B.face_geo("BS_cu"); s = 300 / fh
    tilt = 0.6 * math.sin(t * 2 * math.pi / 6.0) + SM.stress_nod(lambda tt: env_at("baron", tt), t, 2.4)
    lay = B.place(face, s, c, (1120 + dx, 470 + dy), rot=tilt)
    img = B.over(img, B.rim(lay, 0.5, 4, (-1, -1)))
    return B.over(img, arm_screen(RB, keys, t, (1180 + dx * 0.5, 1300), 860, wf=0.8))
LAUGH = [(0.0, "JS_cu"), (0.10, "JS_laugh1"), (0.18, "JS_laugh2"), (0.27, "JS_laugh"), (1.18, "JS_laugh2"), (1.30, "JS_laugh_out")]
def p2_jax(t):
    img = B.rim_plate(t, 1.15, 2.0)
    lo = 136.549 - 0.12; kk = t - lo
    name = LAUGH[0][1]
    for a, n in LAUGH:
        if kk >= a: name = n
    # drawings change on twos
    if name == "JS_cu": im = head2("JS_cu", "jax", t, seed=4)
    else: im = B.pic(name) if os.path.exists(f"{CX}/{name}.png") else B.pic("JS_laugh")
    back = ease("io", kk / 0.3) - ease("io", (kk - 1.05) / 0.4) if kk > 0 else 0.0
    shake = 6 * math.sin(kk * 2 * math.pi * 5.5) * max(0, min(1, kk / 0.3)) * max(0, 1 - max(0, kk - 0.9) / 0.4) if kk > 0 else 0
    dx, dy = B.drift(t, 4, 5)
    c, fh = B.face_geo("JS_cu"); s = 300 / fh
    lay = B.place(im, s, c, (800 + dx, 470 + dy - 12 * back + shake), rot=-3.0 * back + 0.9 * math.sin(t * 2 * math.pi / 6))
    img = B.over(img, B.rim(lay, 0.5, 4, (-1, -1)))
    fogk = max(0.0, min(1.0, kk / 0.5)) * max(0.0, 1 - max(0.0, kk - 1.4) / 0.8) if kk > 0 else 0.0
    if fogk > 0:
        fog = np.zeros((H, W), np.float32); cv2.ellipse(fog, (int(840 + dx), int(730 + dy)), (240, 90), 0, 0, 360, 1.0, -1)
        fog = cv2.GaussianBlur(fog, (0, 0), 40) * 0.22 * fogk
        img = img * (1 - fog[..., None]) + fog[..., None] * 0.92
    return img
def p2(t):
    if t < 136.349: return p2_baron(t)
    if t < 137.893: return p2_jax(t)
    return B.rim_shot(t, B.shot_at(t))

def frame(t):
    img = p1(t) if t < 30 else p2(t)
    return B.finish(img, t)

# ---------------------------------------------------------------- arm placement data (picture space)
ARM = {}
def setup_arm():
    a = B.pic("Jk_elbow")[..., 3]; b = B.pic("Jk_elbow_noarm")[..., 3]
    diff = (np.abs(a - b) > 0.5).astype(np.uint8)
    diff = cv2.morphologyEx(diff, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    ys, xs = np.nonzero(diff)
    if len(ys) == 0:
        ys, xs = np.nonzero(a > 0.5)
    top = ys.min(); sx = float(xs[ys < top + 12].mean())
    L = float(max(200, (ys.max() - top) * 1.05))
    # read by eye from the picture (the alpha difference also picked up re-drawn edges): free arm = his left,
    # screen-right, toward Mira
    ARM["jax_two"] = {"shoulder": (995.0, 345.0), "len": 430.0, "front": True}
    json.dump(ARM, open(f"{OUT}/arm_setup.json", "w"))
setup_arm()

def chunk(args):
    a, b, fn = args; cv2.setNumThreads(1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", fn], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    args = sys.argv[2:]
    if "--still" in args:
        for tt in args[args.index("--still") + 1:]:
            cv2.imwrite(f"{OUT}/still_{float(tt):07.2f}.jpg", cv2.cvtColor(frame(float(tt)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit(0)
    jobs = []
    for pi, (a, b) in enumerate(PASS):
        fa, fb = int(round(a * FPS)), int(round(b * FPS)); n = 4; sz = math.ceil((fb - fa) / n)
        for i in range(n): jobs.append((fa + i * sz, min(fb, fa + (i + 1) * sz), f"{OUT}/p{pi}_{i}.mp4"))
    import multiprocessing as mpc
    w0 = time.time()
    with mpc.get_context("spawn").Pool(4) as pool: pool.map(chunk, jobs)
    for pi in range(2):
        open(f"{OUT}/p{pi}.txt", "w").write("".join(f"file 'p{pi}_{i}.mp4'\n" for i in range(4)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/p{pi}.txt", "-c", "copy", f"{OUT}/after{pi}.mp4"], check=True)
    print("done", round(time.time() - w0, 1))
