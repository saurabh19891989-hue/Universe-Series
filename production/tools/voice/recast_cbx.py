"""Chatterbox-Turbo job runner (MIT). Run in voice2/v_cbx.
Usage: python -I recast_cbx.py <threads> jobs.json
jobs.json: list of {"key", "ref" (wav path), "text" (may contain Turbo tags), "seed", "temperature"?, "out" (wav path)}.
Skips jobs whose output exists. Appends timing to <jobs>.timings.json (wall, cpu, audio seconds, threads, load)."""
import os, sys, json, time, resource
import torch, soundfile as sf

THREADS = int(sys.argv[1])
torch.set_num_threads(THREADS)
from chatterbox.tts_turbo import ChatterboxTurboTTS

jobs = json.load(open(sys.argv[2]))
tp = sys.argv[2].replace(".json", "") + ".timings.json"
T = json.load(open(tp)) if os.path.exists(tp) else {}
m = ChatterboxTurboTTS.from_pretrained("cpu")
cur = None
for j in jobs:
    if os.path.exists(j["out"]):
        continue
    if cur != j["ref"]:
        m.prepare_conditionals(j["ref"])
        cur = j["ref"]
    torch.manual_seed(int(j["seed"]))
    t0, c0 = time.time(), time.process_time()
    w = m.generate(j["text"], temperature=float(j.get("temperature", 0.8)))
    os.makedirs(os.path.dirname(j["out"]), exist_ok=True)
    sf.write(j["out"], w.squeeze(0).cpu().numpy(), m.sr)
    d = w.shape[-1] / m.sr
    T[j["key"]] = dict(wall_s=round(time.time() - t0, 2), cpu_s=round(time.process_time() - c0, 2), audio_s=round(d, 2),
                       threads=THREADS, load1=round(os.getloadavg()[0], 2),
                       rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2))
    print(j["key"], T[j["key"]], flush=True)
    json.dump(T, open(tp, "w"), indent=1)
