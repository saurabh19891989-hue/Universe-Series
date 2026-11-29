"""Make scoring item lists for every rendered take under <s6>/raw (keys "<engine>/<line id>_t<n>"; Kokoro = "kokoro/<id>_t1").
Usage: python3 recast_items.py <s6>   -> <s6>/scores/items.json (wer/measure) and items_sim.json (vs the reference used)"""
import json, os, sys
S6 = sys.argv[1]
L = json.load(open(f"{S6}/lines.json"))
CH = json.load(open(f"{S6}/choice.json")) if os.path.exists(f"{S6}/choice.json") else {}
os.makedirs(f"{S6}/scores", exist_ok=True)
items, sims = [], []
for l in L:
    k = f"{S6}/raw/kokoro/{l['id']}.wav"
    if os.path.exists(k):
        items.append(dict(key=f"kokoro/{l['id']}_t1", wav=k, text=l["spoken"]))
    for eng in ("cbx", "cbxjax"):
        for t in l["takes"]:
            w = f"{S6}/raw/{eng}/{l['id']}_t{t['take']}.wav"
            if not os.path.exists(w):
                continue
            key = f"{eng}/{l['id']}_t{t['take']}"
            items.append(dict(key=key, wav=w, text="" if l.get("laugh") else l["spoken"]))
            ref = f"{S6}/refs/JAX_KOKORO.wav" if eng == "cbxjax" else CH.get(l["speaker"])
            if ref:
                sims.append(dict(key=key, wav=w, ref=ref))
json.dump(items, open(f"{S6}/scores/items.json", "w"), indent=1)
json.dump(sims, open(f"{S6}/scores/items_sim.json", "w"), indent=1)
print(len(items), len(sims))
