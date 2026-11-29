"""Voice-quality numbers for recasting (proxies only; agents cannot hear). Run in voice2/v_qwen (librosa + praat-parselmouth).
Usage: python -I recast_measure.py items.json > out.json     items: [{"key", "wav", "text"}]
Per file: duration, speech span, words/s, f0 median and 5-95 % range (Praat), jitter (local %), shimmer (local %),
HNR (dB, Praat harmonicity cc), share of energy below 250 Hz, spectral centroid of active frames, share of energy
3-5 kHz (shrillness band), attack = median rise rate of the 10 ms dB envelope over the 60 ms after each onset (dB/10 ms;
lower = softer attacks), peak dBFS, clipped samples, lead/trail silence."""
import sys, json, re
import numpy as np, soundfile as sf, librosa, parselmouth
from parselmouth.praat import call


def words(t):
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"\[[^\]]+\]", " ", t)))


def measure(wav, text):
    x, sr = sf.read(wav, dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    peak = float(np.max(np.abs(x)) + 1e-9)
    y = librosa.resample(x, orig_sr=sr, target_sr=16000) if sr != 16000 else x
    hop = 160
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=400, hop_length=hop)[0] + 1e-9)
    act = db > db.max() - 35
    idx = np.where(act)[0]
    lead, trail = idx[0] * hop / 16000, (len(db) - 1 - idx[-1]) * hop / 16000
    span = (idx[-1] - idx[0] + 1) * hop / 16000
    # attacks: onsets where envelope crosses (max-30) dB upward after >=60 ms below
    thr = db.max() - 30
    rates = []
    below = 0
    for i in range(1, len(db) - 6):
        if db[i - 1] < thr:
            below += 1
        else:
            below = 0
        if db[i] >= thr and db[i - 1] < thr and below >= 0 and i > 0:
            seg = db[i:i + 6]
            rates.append(float((seg.max() - db[i - 1]) / max(1, int(np.argmax(seg)) + 1)))
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop)) ** 2
    f = librosa.fft_frequencies(sr=16000, n_fft=1024)
    n = min(S.shape[1], len(act))
    Sa = S[:, :n][:, act[:n]]
    tot = Sa.sum() + 1e-12
    low = Sa[f < 250].sum() / tot
    band35 = Sa[(f >= 3000) & (f <= 5000)].sum() / tot
    Ma = np.sqrt(Sa)  # magnitude-weighted centroid (the usual definition)
    cen = float((f[:, None] * Ma).sum() / (Ma.sum() + 1e-12))
    snd = parselmouth.Sound(y.astype(np.float64), 16000)
    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=60.0, pitch_ceiling=500.0)
    f0 = pitch.selected_array["frequency"]
    f0 = f0[f0 > 0]
    pp = call(snd, "To PointProcess (periodic, cc)", 60, 600)
    jit = call(pp, "Get jitter (local)", 0, 0, 0.0001, 0.02, 1.3) * 100
    shim = call([snd, pp], "Get shimmer (local)", 0, 0, 0.0001, 0.02, 1.3, 1.6) * 100
    hnr = call(snd.to_harmonicity_cc(0.01, 75, 0.1, 1.0), "Get mean", 0, 0)
    return dict(dur_s=round(len(x) / sr, 2), span_s=round(span, 2), wps=round(words(text) / max(span, 0.05), 2),
                f0_med=round(float(np.median(f0)), 1) if len(f0) else None,
                f0_range_st=round(float(12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5))), 1) if len(f0) > 5 else None,
                jitter_pct=round(float(jit), 2), shimmer_pct=round(float(shim), 2), hnr_db=round(float(hnr), 1),
                low250_pct=round(100 * float(low), 1), centroid_hz=int(cen), band3_5k_pct=round(100 * float(band35), 1),
                attack_db_per10ms=round(float(np.median(rates)), 2) if rates else None, n_onsets=len(rates),
                peak_dbfs=round(20 * np.log10(peak), 1), clipped=int(np.sum(np.abs(x) >= 0.999)),
                lead_s=round(lead, 2), trail_s=round(trail, 2))


if __name__ == "__main__":
    items = json.load(open(sys.argv[1]))
    print(json.dumps({it["key"]: measure(it["wav"], it["text"]) for it in items}, indent=1))
