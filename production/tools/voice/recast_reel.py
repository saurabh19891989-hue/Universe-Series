"""Recast 29 Nov casting reel: Baron (current, then each candidate, chosen one marked) on two lines, the same for Mira,
then scene 3 and scene 13 straight through in the chosen voices (dialogue only, standard gaps). Run in voice/v_main.
Usage: python -I recast_reel.py <s6> <dest> <chosen BARON name> <chosen MIRA name> [runner-up names...]
Each clip -20 LUFS (linear); slates spoken by Kokoro am_michael (not a cast voice); parts < 2.9 MB at 112 kbps mono."""
import sys, os, json, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

S6, DEST, CB, CM = sys.argv[1:5]
RUNNERS = sys.argv[5:]
SR, KBPS, MAXB = 44100, 112, 2.85e6
C = json.load(open("/home/user/Universe-Series/production/tools/voice/recast_candidates.json"))
SCR = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
kok = Kokoro(f"{SCR}/voice/models/kokoro/kokoro-v1.0.onnx", f"{SCR}/voice/models/kokoro/voices-v1.0.bin")
tmp = f"{S6}/reel_tmp"
os.makedirs(tmp, exist_ok=True)
os.makedirs(DEST, exist_ok=True)
NUM = "zero one two three four five six seven eight nine ten eleven twelve".split()
n = [0]


def norm(src, target=-20.0):
    n[0] += 1
    dst = f"{tmp}/c{n[0]}.wav"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"loudnorm=I={target}:TP=-1.5:LRA=20:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    af = (f"loudnorm=I={target}:TP=-1.5:LRA=20:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ar", str(SR), "-ac", "1", dst], check=True)
    return sf.read(dst, dtype="float32")[0]


def slate(text):
    a, sr = kok.create(text, voice="am_michael", speed=1.1, lang="en-us")
    n[0] += 1
    p = f"{tmp}/s{n[0]}.wav"
    sf.write(p, a, sr)
    return norm(p, -24.0)


def sil(s):
    return np.zeros(int(SR * s), dtype=np.float32)


def label(name):
    if name.endswith("CURRENT"):
        return "Current voice"
    c = C["candidates"][name]
    kind = "designed voice" if c["engine"] == "qwen-design" else f"Kokoro {c['voice'].replace('_', ' ')}"
    tag = ", chosen" if name in (CB, CM) else (", runner-up" if name in RUNNERS else "")
    return f"Candidate {name.split('_')[1]}, {kind}{tag}"


blocks = []  # (title, segs, rows)
for who in ("BARON", "MIRA"):
    names = [f"{who}_CURRENT"] + [k for k in C["candidates"] if k.startswith(who + "_")]
    for li, t in enumerate(C["test_lines"][who]):
        segs = [slate(f"{who.title()}. Test line {NUM[li + 1]}, {t['id']}."), sil(0.4)]
        rows = []
        for nm in names:
            w = f"{S6}/cast/{nm}_{t['id']}_t1.wav"
            if not os.path.exists(w):
                continue
            segs += [slate(label(nm) + "."), sil(0.3)]
            off = sum(len(s) for s in segs) / SR
            x = norm(w)
            rows.append((off, f"{who} {t['id']:<8} {label(nm)}", os.path.relpath(w, S6), len(x) / SR))
            segs += [x, sil(0.9)]
        blocks.append((f"{who} test line {li + 1} ({t['id']}): \"{t['text']}\"", segs, rows))
for sc in ("3", "13"):
    man = json.load(open(f"{S6}/dialogue/manifest.json"))
    ls = [x for x in man["lines"] if x["scene"] == sc]
    segs = [slate(f"Scene {NUM[int(sc)] if int(sc) <= 12 else 'thirteen'}, straight through, chosen voices."), sil(0.6)]
    rows = []
    for i, x in enumerate(ls):
        if i:
            segs.append(sil(0.30 + x["beat_before_s"]))
        off = sum(len(s) for s in segs) / SR
        y = norm(f"{S6}/dialogue/{x['file']}")
        rows.append((off, f"{x['id']}  {x['text'][:60]}", x["file"], len(y) / SR))
        segs.append(y)
    segs.append(sil(1.0))
    blocks.append((f"Scene {sc} straight through (stems + 0.3 s gaps + 1 s per written beat; no holds, no radio)", segs, rows))

parts, cur = [], []
for b in blocks:
    sec = sum(len(s) for s in b[1]) / SR
    cs = sum(sum(len(s) for s in c[1]) / SR for c in cur)
    if cur and (cs + sec) * KBPS * 125 > MAXB:
        parts.append(cur)
        cur = []
    cur.append(b)
parts.append(cur)


def mmss(t):
    t = round(t, 1)
    return f"{int(t // 60)}:{t % 60:04.1f}"


order = ["Recast casting reel, 29 Nov 2026. Nobody has listened to this (agents cannot hear).",
         f"Chosen: Baron = {CB}, Mira = {CM}. Runners-up: {', '.join(RUNNERS) or 'none'}.",
         "Every clip set to -20 LUFS (linear gain). Slates: Kokoro am_michael (not a cast voice).",
         "Current voices = the Kokoro voices used in sample 5 (Baron bm_fable x0.9 speed, pitch x0.93; Mira bf_alice x0.95, pitch x0.90).", ""]
for pi, p in enumerate(parts, 1):
    fn = f"recast-reel-part{pi}.mp3"
    audio = np.concatenate([s for b in p for s in b[1]])
    sf.write(f"{tmp}/part{pi}.wav", audio, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/part{pi}.wav", "-ac", "1", "-b:a", f"{KBPS}k", f"{DEST}/{fn}"], check=True)
    order.append(f"== {fn}  ({len(audio) / SR:.0f} s, {os.path.getsize(f'{DEST}/{fn}') / 1e6:.2f} MB)")
    t0 = 0.0
    for title, segs, rows in p:
        order.append(f"  {mmss(t0)}  {title}")
        for off, lab, f, d in rows:
            order.append(f"    {mmss(t0 + off)}  {lab}  ({d:.1f} s)  [{f}]")
        t0 += sum(len(s) for s in segs) / SR
    order.append("")
open(f"{DEST}/ORDER.txt", "w").write("\n".join(order) + "\n")
print("\n".join(order))
