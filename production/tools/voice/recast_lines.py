"""Recast 29 Nov: build the line list for E01 script-v5 scenes 3 and 13 with voice direction, plus Kokoro jobs.
Run in voice/v_main:  python -I recast_lines.py <s6 dir>
Writes <s6>/lines.json and <s6>/jobs_kokoro.json.
Direction per line (Chatterbox-Turbo tags, two takes for every line with a performance note) is set here by the
voice builder from the script's notes; Kokoro speed/gain for Jax and Noakes comes from dialogue_stems.delivery()."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tr_parse import parse, lines_of
from dialogue_stems import respell_rules, respell, delivery

S6 = sys.argv[1]
REPO = "/home/user/Universe-Series"
cast = json.load(open(f"{REPO}/episodes/E01/voice-cast.json"))["cast"]
rules = respell_rules()
U = {u["num"]: u for u in parse(f"{REPO}/episodes/E01/script-v5.md")}

# Turbo tag direction per (scene, n): (take1 prefix, take2 prefix). "" = no tag (the reference's natural read).
TAGS = {
    ("3", 1): ("", ""), ("3", 3): ("", ""), ("3", 4): ("", "[sarcastic] "), ("3", 6): ("[sarcastic] ", ""),
    ("3", 8): ("", "[sarcastic] "), ("3", 10): ("[sarcastic] ", ""), ("3", 12): ("", "[surprised] "),
    ("3", 14): ("[sarcastic] ", ""), ("3", 15): ("", ""), ("3", 17): ("", "[sarcastic] "),
    ("3", 20): ("[angry] ", "[dramatic] "),
    # Jax (alternate Chatterbox set)
    ("3", 2): ("", ""), ("3", 5): ("[happy] ", ""), ("3", 7): ("", ""), ("3", 9): ("", "[sarcastic] "),
    ("3", 11): ("[whispering] ", ""), ("3", 13): ("", "[happy] "),
    # Baron, scene 13
    ("13", 1): ("", ""), ("13", 2): ("", ""), ("13", 4): ("", ""), ("13", 6): ("[surprised] ", "[happy] "),
    ("13", 8): ("", "[dramatic] "), ("13", 9): ("", "[dramatic] "), ("13", 11): ("", ""), ("13", 12): ("", "[chuckle] "),
    ("13", 14): ("", ""), ("13", 15): ("[chuckle] ", "[happy] "), ("13", 17): ("", ""), ("13", 18): ("", ""),
    ("13", 19): ("", ""), ("13", 20): ("", ""),
    # Jax, scene 13
    ("13", 3): ("", ""), ("13", 5): ("", ""), ("13", 7): ("[laugh] ", "[chuckle] "), ("13", 10): ("[surprised] ", "[happy] "),
    ("13", 13): ("[happy] ", ""), ("13", 16): ("", ""),
}
LAUGH_TEXTS = ["[laugh]", "[laugh] Ha!", "[laugh] [laugh]", "[laugh] Ha ha ha!", "[laugh] Ha! Ha ha.", "[laugh] Ha ha ha ha.",
               "[chuckle] [laugh] Ha ha ha!", "[laugh] Hah! Ha ha ha.", "[laugh] Ha ha! Ha."]

lines = []
for sc in ("3", "13"):
    n = 0
    raw = [l for l in lines_of(U[sc]) if l["kind"] == "line"]
    for k, l in enumerate(raw):
        parens = " ".join(l["parens"])
        text = l["text"]
        if parens.endswith(",") or (parens.count("(") > parens.count(")")):  # wrapped note: second half sits in the text
            m = re.match(r"^([^)]*\))\s*(.*)$", text)
            if m:
                parens, text = parens + " " + m.group(1), m.group(2)
        n += 1
        spk = l["cue"].split(" (")[0]
        note = parens.strip()
        lines.append(dict(id=f"E01v5_S{int(sc):02d}_L{n:02d}_{spk}", scene=sc, n=n, src_n=k + 1, speaker=spk, cue=l["cue"],
                          note=note, text=text, spoken=respell(text, rules), script_line=l["line"]))
        if sc == "13" and text.startswith("In mid-air."):  # the action line after it: Jax's real laugh
            n += 1
            lines.append(dict(id=f"E01v5_S13_L{n:02d}_JAX", scene=sc, n=n, src_n=None, speaker="JAX", cue="JAX (action line)",
                              note="(action line) Jax laughs. In spite of himself — a real one, head back in the helmet.",
                              text="[laugh]", spoken="[laugh]", script_line=None, laugh=True))
# attach tags (src_n keys refer to the script order before the laugh was inserted)
for l in lines:
    if l.get("laugh"):
        l["takes"] = [dict(take=i + 1, text=t) for i, t in enumerate(LAUGH_TEXTS)]
        continue
    t1, t2 = TAGS.get((l["scene"], l["src_n"]), ("", ""))
    takes = [dict(take=1, text=t1 + l["spoken"])]
    if l["note"] or l["speaker"] in ("MIRA", "BARON"):  # recast voices: always two takes
        takes.append(dict(take=2, text=t2 + l["spoken"]))
    l["takes"] = takes
    if l["speaker"] in ("JAX", "NOAKES"):
        c = cast[l["speaker"]]
        d = delivery([l["note"]] if l["note"] else [])
        l["kokoro"] = dict(voice=c["voice"], speed=round(min(max(c["speed"] * d["speed"], 0.55), 1.7), 3), pitch=c["pitch"],
                           formant=c["formant"], lang=c["lang"], gain_db=d["gain"])
        if l["id"] == "E01v5_S03_L13_JAX":  # at 1.08 Whisper heard "Leap Bloomer"; 1.0 reads clean
            l["kokoro"].update(speed=1.0, override='speed 1.0 (at 1.08 Whisper heard "Leap Bloomer")')
# extra Mira takes added after the first scoring pass (29 Nov): short lines under 0.75 similarity, and slow dry lines
# re-read with commas instead of full stops (punctuation only; words unchanged) for pace
EXTRA = {"E01v5_S03_L01_MIRA": ["Next.", "[sarcastic] Next."],
         "E01v5_S03_L03_MIRA": ["It's procedure, next.", "[sarcastic] It's procedure, next."],
         "E01v5_S03_L04_MIRA": ["Parcel one, sealed, seized at fourteen-nineteen.", "[sarcastic] Parcel one, sealed, seized at fourteen-nineteen."],
         "E01v5_S03_L14_MIRA": ["It isn't late, Captain, it's blank.", "[sarcastic] It isn't late, Captain, it's blank."],
         "E01v5_S03_L15_MIRA": ["Holding bay.", "[sarcastic] Holding bay."]}
for l in lines:
    for i, t in enumerate(EXTRA.get(l["id"], [])):
        l["takes"].append(dict(take=3 + i, text=t))
json.dump(lines, open(f"{S6}/lines.json", "w"), indent=1)

jobs = []
for l in lines:
    if "kokoro" in l:
        k = l["kokoro"]
        jobs.append(dict(key=l["id"], text=l["spoken"], out=f"{S6}/raw/kokoro/{l['id']}.wav", **{x: k[x] for x in ("voice", "speed", "pitch", "formant", "lang")}))
# current Baron and Mira on the casting test lines + their casting text (baselines), and Kokoro Mira candidates
C = json.load(open(f"{REPO}/production/tools/voice/recast_candidates.json"))
for who in ("BARON", "MIRA"):
    c = cast[who]
    base = dict(voice=c["voice"], speed=c["speed"], pitch=c["pitch"], formant=c["formant"], lang=c["lang"])
    jobs.append(dict(key=f"{who}_CURRENT_ref", text=C["casting_text"][who], out=f"{S6}/refs/{who}_CURRENT.wav", **base))
    for t in C["test_lines"][who]:
        jobs.append(dict(key=f"{who}_CURRENT_{t['id']}", text=t["text"], out=f"{S6}/cast/{who}_CURRENT_{t['id']}_t1.wav", **base))
for name, c in C["candidates"].items():
    if c["engine"] == "kokoro":
        jobs.append(dict(key=f"{name}_ref", text=C["casting_text"]["MIRA"], out=f"{S6}/refs/{name}.wav", voice=c["voice"], speed=c["speed"],
                         pitch=1.0, formant="preserved", lang=c["lang"]))
json.dump(jobs, open(f"{S6}/jobs_kokoro.json", "w"), indent=1)
for l in lines:
    print(l["id"], "|", l["note"], "|", " // ".join(t["text"] for t in l["takes"]), "|", l.get("kokoro", {}).get("speed"))
