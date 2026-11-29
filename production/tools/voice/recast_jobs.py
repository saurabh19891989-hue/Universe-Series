"""Build Chatterbox job files for the recast render from <s6>/lines.json.
Usage: python3 recast_jobs.py <s6> <who: JAX|RECAST> <ref BARON> <ref MIRA>   (refs ignored for JAX; JAX uses refs/JAX_KOKORO.wav)
Seeds: 7000 + 100*scene + 10*n + take (extra Mira takes 3-4: 9000 + 10*n + take) (fixed, so any take can be re-rendered exactly)."""
import json, sys
S6, who = sys.argv[1], sys.argv[2]
L = json.load(open(f"{S6}/lines.json"))
jobs = []
for l in L:
    if who == "JAX":
        if l["speaker"] != "JAX":
            continue
        ref, eng = f"{S6}/refs/JAX_KOKORO.wav", "cbxjax"
    else:
        if l["speaker"] not in ("BARON", "MIRA"):
            continue
        ref, eng = {"BARON": sys.argv[3], "MIRA": sys.argv[4]}[l["speaker"]], "cbx"
    for t in l["takes"]:
        jobs.append(dict(key=f"{eng}/{l['id']}_t{t['take']}", ref=ref, text=t["text"], seed=(7000 + 100 * int(l["scene"]) + 10 * l["n"] + t["take"]) if (t["take"] <= 2 or l.get("laugh")) else (9000 + 10 * l["n"] + t["take"]),
                         out=f"{S6}/raw/{eng}/{l['id']}_t{t['take']}.wav"))
# laugh first so it is ready early
jobs.sort(key=lambda j: (0 if "S13_L12" in j["key"] else 1))
name = "jobs_jax.json" if who == "JAX" else "jobs_recast.json"
json.dump(jobs, open(f"{S6}/{name}", "w"), indent=1)
print(name, len(jobs))
