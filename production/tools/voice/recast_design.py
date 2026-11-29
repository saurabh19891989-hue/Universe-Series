"""Recast 29 Nov: render the Qwen3-TTS 1.7B VoiceDesign casting clips listed in recast_candidates.json.
Run in voice2/v_qwen:  python -I recast_design.py <threads> <outdir> [NAME ...]
Writes <outdir>/<NAME>.wav (24 kHz) and <outdir>/<NAME>.json (desc, text, seed, model snapshot, sha256)."""
import os, sys, glob, json, time, hashlib, torch, soundfile as sf

torch.set_num_threads(int(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(f"{HERE}/recast_candidates.json"))
names = sys.argv[3:] or [k for k, v in C["candidates"].items() if v["engine"] == "qwen-design"]
from qwen_tts import Qwen3TTSModel

V2 = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad/voice2"
snap = glob.glob(f"{V2}/hf/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-VoiceDesign/snapshots/*")[0]
m = Qwen3TTSModel.from_pretrained(snap, device_map="cpu", dtype=torch.bfloat16)
for n in names:
    c = C["candidates"][n]
    text = C["casting_text"][n.split("_")[0]]
    torch.manual_seed(c["seed"])
    t = time.time()
    w, sr = m.generate_voice_design(text=text, language="English", instruct=c["desc"])
    p = f"{out}/{n}.wav"
    sf.write(p, w[0], sr)
    meta = dict(name=n, engine="Qwen3-TTS-12Hz-1.7B-VoiceDesign bf16", snapshot=os.path.basename(snap), seed=c["seed"],
                desc=c["desc"], text=text, seconds=round(len(w[0]) / sr, 2), compute_s=round(time.time() - t, 1),
                threads=int(sys.argv[1]), sha256=hashlib.sha256(open(p, "rb").read()).hexdigest())
    json.dump(meta, open(f"{out}/{n}.json", "w"), indent=1)
    print(n, meta["seconds"], "s audio,", meta["compute_s"], "s compute", flush=True)
