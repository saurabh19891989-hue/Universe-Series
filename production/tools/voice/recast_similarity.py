"""Speaker similarity (cosine of Chatterbox VoiceEncoder embeddings, MIT) of each take to a reference clip.
Run in voice2/v_cbx.  Usage: python -I recast_similarity.py items.json > out.json   items: [{"key", "wav", "ref"}]
Same-speaker clips usually score above ~0.75; very short clips score lower."""
import sys, json
import numpy as np, librosa
from chatterbox.models.voice_encoder import VoiceEncoder
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file

ve = VoiceEncoder()
ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox-turbo", "ve.safetensors")))
ve.eval()
cache = {}


def emb(p):
    if p not in cache:
        y, _ = librosa.load(p, sr=16000)
        e = np.asarray(ve.embeds_from_wavs([y], sample_rate=16000, as_spk=False)).mean(0)
        cache[p] = e / np.linalg.norm(e)
    return cache[p]


items = json.load(open(sys.argv[1]))
print(json.dumps({it["key"]: round(float(emb(it["wav"]) @ emb(it["ref"])), 3) for it in items}, indent=1))
