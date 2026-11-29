"""Word error rate per take (faster-whisper small int8, CPU, beam 5; same normalisation as wer.py). Run in voice/v_main.
Usage: python -I recast_wer.py items.json > out.json   items: [{"key", "wav", "text"}]  (tags in [] are ignored)"""
import sys, os, re, json, subprocess
import numpy as np, jiwer
from faster_whisper import WhisperModel

SCR = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
W = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()


def norm(t):
    t = re.sub(r"\[[^\]]+\]", " ", t).lower().replace("—", " ").replace("-", " ").replace("’", "'")
    t = t.replace("dr ", "doctor ").replace("ochakoff", "ochakov").replace("ochakow", "ochakov").replace("oczakow", "ochakov")
    t = t.replace("midair", "mid air")
    t = re.sub(r"\b14[: ]?19\b", "fourteen nineteen", t)
    t = re.sub(r"\b(\d{1,2})\b", lambda m: W[int(m.group(1))] if int(m.group(1)) <= 20 else m.group(1), t)
    t = re.sub(r"[^a-z0-9' ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


m = WhisperModel("small", device="cpu", compute_type="int8", download_root=f"{SCR}/voice/whisper",
                 cpu_threads=int(os.environ.get("OMP_NUM_THREADS", "2")))
out = {}
for it in json.load(open(sys.argv[1])):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", it["wav"], "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(raw, dtype=np.float32), language="en", beam_size=5)
    hyp = " ".join(s.text for s in segs).strip()
    ref = norm(it["text"])
    out[it["key"]] = dict(wer=round(jiwer.wer(ref, norm(hyp) or "x"), 3) if ref else None, heard=hyp)
print(json.dumps(out, indent=1))
