"""Kokoro job runner (Apache-2.0), same voice chain as dialogue_stems.py (speed, rubberband pitch with formant
mode, optional band-limit). Run in voice/v_main.
Usage: python -I recast_kokoro.py jobs.json
jobs.json: list of {"key", "voice", "speed", "pitch", "formant", "lang", "text", "out"}; output 24 kHz WAV."""
import os, sys, json, time, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

KD = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad/voice/models/kokoro"
k = Kokoro(f"{KD}/kokoro-v1.0.onnx", f"{KD}/voices-v1.0.bin")
jobs = json.load(open(sys.argv[1]))
tp = sys.argv[1].replace(".json", "") + ".timings.json"
T = json.load(open(tp)) if os.path.exists(tp) else {}
for j in jobs:
    if os.path.exists(j["out"]):
        continue
    t0 = time.time()
    a, sr = k.create(j["text"], voice=j["voice"], speed=float(j["speed"]), lang=j["lang"])
    x = np.asarray(a, dtype="float32")
    chain = []
    if abs(float(j.get("pitch", 1.0)) - 1) > 1e-6:
        chain.append(f"rubberband=pitch={j['pitch']}:formant={j.get('formant', 'preserved')}")
    if j.get("band"):
        chain.append("highpass=f=250,lowpass=f=4500")
    if chain:
        p = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", ",".join(chain),
                            "-f", "f32le", "-ar", str(sr), "-ac", "1", "-"], input=x.tobytes(), capture_output=True, check=True)
        x = np.frombuffer(p.stdout, dtype="<f4")
    os.makedirs(os.path.dirname(j["out"]), exist_ok=True)
    sf.write(j["out"], x, sr)
    T[j["key"]] = dict(wall_s=round(time.time() - t0, 2), audio_s=round(len(x) / sr, 2))
    print(j["key"], T[j["key"]], flush=True)
json.dump(T, open(tp, "w"), indent=1)
