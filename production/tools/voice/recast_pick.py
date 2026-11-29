"""Recast 29 Nov: pick a take per line by numbers, trim, optional time-stretch (max ±8 %), 48 kHz mono 24-bit,
−23 LUFS (linear gain, two-pass loudnorm measure, true peak ≤ −1.5 dBTP), and write the manifest. Run in voice/v_main.
Usage: python -I recast_pick.py <s6> <set>      set = main | alt-jax | baron-natural (scene 13 Baron lines, no speed-up)
Inputs in <s6>: lines.json, choice.json ({"BARON": ref, "MIRA": ref, "JAX": ref}), scores/{wer,sim,measure}.json keyed
"<engine>/<line id>_t<n>", raw/<engine>/<line id>_t<n>.wav (engine cbx | cbxjax) and raw/kokoro/<line id>.wav.
Rules: candidate must have WER ≤ 0.15 (laugh takes exempt), similarity to its reference ≥ 0.75 (Chatterbox),
no clipped samples, words/s within 1.6–6.0 (laugh: 0.6–4.0 s long). Among passing takes: lowest WER, then pace
(Mira: brisker; Baron: words/s closest to 2.9; Jax: closest to 3.6), then higher similarity. If none pass, the take
with the best (WER, similarity) is used and flagged. Scene 13 Baron lines are sped up uniformly (≤ 8 %) only if the
scene's stems plus standard gaps exceed TARGET_S13."""
import sys, os, json, re, subprocess, hashlib
import numpy as np, soundfile as sf

S6, SET = sys.argv[1], sys.argv[2]
SR = 48000
TARGET_S13 = float(os.environ.get("TARGET_S13", "70"))
GAP = 0.30          # standard gap between lines for the end-to-end timing
BEAT = 1.0          # written "(beat" inside a speech or before a line
L = json.load(open(f"{S6}/lines.json"))
CH = json.load(open(f"{S6}/choice.json"))
W = json.load(open(f"{S6}/scores/wer.json"))
SIM = json.load(open(f"{S6}/scores/sim.json"))
M = json.load(open(f"{S6}/scores/measure.json"))
out_dir = {"main": f"{S6}/dialogue", "alt-jax": f"{S6}/dialogue/alt-jax", "baron-natural": f"{S6}/dialogue/alt-baron-natural-pace"}[SET]
os.makedirs(out_dir, exist_ok=True)
PACE = {"BARON": 2.9, "JAX": 3.6}


def engine_for(l):
    if l["speaker"] in ("MIRA", "BARON"):
        return "cbx"
    if l["speaker"] == "JAX" and (l.get("laugh") or SET == "alt-jax"):
        return "cbxjax"
    return "kokoro"


def pick(l):
    eng = engine_for(l)
    if eng == "kokoro":
        k = f"kokoro/{l['id']}_t1"
        return eng, k, dict(wer=W[k]["wer"], heard=W[k]["heard"], sim=None, flags=[])
    cands = []
    for t in l["takes"]:
        k = f"{eng}/{l['id']}_t{t['take']}"
        if k not in M:
            continue
        m, w, s = M[k], W[k]["wer"] if W[k]["wer"] is not None else 0.0, SIM.get(k, 0.0)
        ok_len = (0.6 <= m["dur_s"] <= 4.0) if l.get("laugh") else (1.6 <= m["wps"] <= 6.0)
        passed = (l.get("laugh") or w <= 0.15) and s >= 0.75 and m["clipped"] == 0 and ok_len
        if l["speaker"] == "MIRA":
            pace = -m["wps"]
        elif l.get("laugh"):
            pace = abs(m["dur_s"] - 2.0)
        else:
            pace = abs(m["wps"] - PACE.get(l["speaker"], 3.0))
        cands.append((not passed, 0 if l.get("laugh") else round(w, 2), round(pace, 1), -s, k, w, s, t["take"]))
    cands.sort()
    best = cands[0]
    flags = [] if not best[0] else ["no take passed all checks; best by (WER, similarity) used"]
    if l.get("laugh"):
        flags.append("laugh: no words; picked by duration (target ~2 s) and similarity")
    return eng, best[4], dict(wer=None if l.get("laugh") else best[5], heard=W[best[4]]["heard"], sim=best[6], flags=flags, considered=len(cands))


def ff(path, chain):
    af = ",".join([c for c in chain if c] + [f"aresample={SR}"])
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af", af, "-ac", "1", "-f", "f32le", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype="<f4").copy()


def trim(x, rel_db=-45, keep=0.03):
    e = np.abs(x)
    thr = e.max() * 10 ** (rel_db / 20)
    idx = np.where(e > thr)[0]
    y = x[max(0, idx[0] - int(keep * SR)): min(len(x), idx[-1] + int(keep * SR) + 1)].copy()
    n = int(0.01 * SR)
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y


def lufs_norm(x, target=-23.0):
    tmp = f"{S6}/tmp_norm.wav"
    sf.write(tmp, x, SR)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", f"loudnorm=I={target}:TP=-1.5:LRA=20:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    g = target - float(j["input_i"])
    y = x * 10 ** (g / 20)
    pk = 20 * np.log10(np.max(np.abs(y)) + 1e-9)
    if pk > -1.5:
        y = y * 10 ** ((-1.5 - pk) / 20)
    return y.astype("float32"), float(j["input_i"]), round(g, 2)


chosen = []
for l in L:
    if SET == "alt-jax" and l["speaker"] != "JAX":
        continue
    if SET == "baron-natural" and not (l["speaker"] == "BARON" and l["scene"] == "13"):
        continue
    eng, key, info = pick(l)
    chosen.append((l, eng, key, info))


def stem(l, eng, key, tempo=1.0):
    src = f"{S6}/raw/{key}.wav" if eng != "kokoro" else f"{S6}/raw/kokoro/{l['id']}.wav"
    chain = [f"rubberband=tempo={tempo:.4f}:pitchq=quality" if abs(tempo - 1) > 1e-4 else ""]
    return trim(ff(src, chain))


def beats(l):
    return BEAT if re.search(r"\(beat|\bbeat\b|after a moment", l["note"]) else 0.0


# scene 13 fit (main set only)
tempo_b13 = 1.0
if SET == "main":
    s13 = [(l, eng, key) for l, eng, key, _ in chosen if l["scene"] == "13"]
    tot = sum(len(stem(l, e, k)) / SR for l, e, k in s13) + GAP * (len(s13) - 1) + sum(beats(l) for l, _, _ in s13)
    baron = sum(len(stem(l, e, k)) / SR for l, e, k in s13 if l["speaker"] == "BARON")
    if tot > TARGET_S13 and baron > 0:
        need = tot - TARGET_S13
        tempo_b13 = min(1.08, baron / max(baron - need, 0.1))
    print(f"scene 13 before stretch: {tot:.1f} s (Baron {baron:.1f} s); Baron tempo x{tempo_b13:.3f}")

manifest = []
for l, eng, key, info in chosen:
    tempo = tempo_b13 if (l["scene"] == "13" and l["speaker"] == "BARON") else 1.0
    if l["speaker"] == "MIRA" and info.get("sim") is not None:
        wps = M[key]["wps"]
        if wps < 3.0 and not re.search(r"slower|soft|quiet", l["note"]):
            tempo = min(1.08, 3.0 / wps)          # brisk dry lines, at most 8 % faster
    y = stem(l, eng, key, tempo)
    y, in_lufs, gain = lufs_norm(y)
    fn = f"{l['id']}.wav"
    sf.write(f"{out_dir}/{fn}", y, SR, subtype="PCM_24")
    ref = CH.get("JAX" if eng == "cbxjax" else l["speaker"]) if eng != "kokoro" else None
    manifest.append(dict(id=l["id"], scene=l["scene"], n=l["n"], speaker=l["speaker"], text=l["text"], spoken=l["spoken"],
                         performance_note=l["note"], file=fn, seconds=round(len(y) / SR, 3),
                         engine={"cbx": "Chatterbox-Turbo (MIT), CPU", "cbxjax": "Chatterbox-Turbo (MIT), CPU",
                                 "kokoro": "Kokoro-82M v1.0 (Apache-2.0) via kokoro-onnx"}[eng],
                         kokoro=l.get("kokoro") if eng == "kokoro" else None,
                         reference=os.path.basename(ref) if ref else None,
                         take_chosen=None if eng == "kokoro" else int(key.rsplit("_t", 1)[1]), takes_rendered=len(l["takes"]) if eng != "kokoro" else 1,
                         take_text=None if eng == "kokoro" else next(t["text"] for t in l["takes"] if t["take"] == int(key.rsplit("_t", 1)[1])),
                         word_accuracy=None if info["wer"] is None else round(1 - info["wer"], 3), wer=info["wer"], heard=info["heard"],
                         similarity=info["sim"], tempo=round(tempo, 3), source_lufs=round(in_lufs, 1), gain_db=gain,
                         beat_before_s=beats(l), flags=info["flags"]))
    print(fn, manifest[-1]["seconds"], "s", eng, key, "wer", info["wer"], "sim", info["sim"], "tempo", round(tempo, 3), info["flags"])
summ = {}
for sc in ("3", "13"):
    ms = [x for x in manifest if x["scene"] == sc]
    if ms:
        st = sum(x["seconds"] for x in ms)
        summ[sc] = dict(lines=len(ms), stems_s=round(st, 1),
                        end_to_end_s=round(st + GAP * (len(ms) - 1) + sum(x["beat_before_s"] for x in ms), 1))
json.dump(dict(set=SET, sample_rate=SR, format="WAV mono 24-bit", loudness="-23 LUFS integrated per stem, true peak <= -1.5 dBTP",
               gap_model=f"{GAP} s between lines + {BEAT} s per written beat (no holds)", scene_timing=summ,
               baron_s13_tempo=round(tempo_b13, 3), lines=manifest),
          open(f"{out_dir}/manifest.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(summ))
