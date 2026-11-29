#!/usr/bin/env python3
"""E01 stills runner helper.
  e01.py run ID [ID ...]          run jobs (max 2 parallel) through the wrapper; makes review images
  e01.py accept ID "note"         convert accepted PNG -> JPG in stills, keep PNG, log
  e01.py reject ID "note"         log a rejected attempt (deletes the png)
  e01.py mark ID STATUS "note"    set status (failed / waiting for reference / skipped pending approval)
  e01.py allowance LABEL          read newest rollout rate_limits, log it
Prompt overrides: overrides/ID.txt (image prompt) and overrides/ID.note (extra ref note).
"""
import glob, json, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import threading
LOCK = threading.Lock()

REPO = Path("/home/user/Universe-Series")
BASE = Path("/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad/cx/e01")
WRAP = REPO / "production/tools/look/codex_image.py"
JOBS = {j["id"]: j for j in json.load(open(REPO / "episodes/E01/image-jobs.json"))}
LOG = REPO / "episodes/E01/stills-log.json"
STOP = BASE / "STOP"

REFMAP = {
    "assets/sets/customs/desk.jpg": "assets/sets/customs/desk-glass-screen.jpg",
    "assets/sets/customs/board.jpg": "assets/sets/customs/clamp-console-board.jpg",
    "assets/sets/customs/clamp-console.jpg": "assets/sets/customs/clamp-console-board.jpg",
    "assets/sets/hatchet/parlour.jpg": "assets/sets/inn/parlour.jpg",
    "assets/sets/hatchet/coldstore.jpg": "assets/sets/inn/cold-store.jpg",
    "assets/sets/hatchet/exterior.jpg": "assets/sets/inn/exterior.jpg",
    "assets/sets/postchaise/cab.jpg": "assets/sets/postchaise/cab-interior.jpg",
    "assets/sets/apron/master.jpg": "assets/sets/bay9/apron.jpg",
    "assets/props/posthorn/master.jpg": "assets/props/posthorn/frosted.jpg",
    "assets/props/inlaid-box/master.jpg": "assets/characters/chichikov/ref-hands-box.jpg",
}
WINDOW_REFS = {"assets/sets/customs/master.jpg", "assets/sets/customs/desk-glass-screen.jpg",
               "assets/sets/customs/clamp-console-board.jpg"}


def load_log():
    return json.loads(LOG.read_text()) if LOG.exists() else {"jobs": {}, "allowance": [], "ref_substitutions": REFMAP}


def save_log(d):
    d["ref_substitutions"] = REFMAP
    LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False))


def entry(d, jid):
    j = JOBS[jid]
    return d["jobs"].setdefault(jid, {"priority": j["priority"], "status": "pending", "attempts": 0,
                                      "seconds": [], "tokens": [], "notes": []})


def refs_for(jid):
    out, missing = [], []
    for r in JOBS[jid]["references"]:
        r2 = REFMAP.get(r, r) if not (REPO / r).exists() else r
        r2 = bright_ref(r2) if "/sets/" in r2 else r2
        (out if (REPO / r2).exists() else missing).append(r2 if (REPO / r2).exists() else r)
    return out, missing


def parts(jid):
    p = JOBS[jid]["prompt"]
    note = re.search(r"more than one image\.\s*(.*?)\s*Image prompt:", p, re.S).group(1)
    img = re.search(r"Image prompt:\s*(.*?)\s*After saving", p, re.S).group(1)
    return note, img


OLD_STYLE = ("Photorealistic cinematic film still, 35mm, shallow depth of field, practical lighting, natural skin "
             "texture, muted teal-and-amber grade, worn practical costumes, no logos, no readable text, looks like a "
             "frame from a live-action science fiction film, not an illustration, not CGI.")
NEW_STYLE = ("Photorealistic cinematic film still, 35mm, shallow depth of field, bright and well lit, rich vivid colour, "
             "clear readable faces, natural skin texture, worn practical costumes, no logos, no readable text, looks like "
             "a frame from a big colourful live-action science fiction adventure film, not an illustration, not CGI.")
DARK_OK = set(os.environ.get("E01_DARK_OK", "").split())
BRIGHTEN = [("near-total darkness", "deep shadow with warm practical glow"), ("dying amber screens", "glowing amber and teal screens"),
            ("dimly lit", "warmly lit"), ("dim ", "warmly lit "), ("muted", "rich"), ("murky", "clear")]


def brighten(jid, img):
    img = img.replace(OLD_STYLE, NEW_STYLE)
    if jid in DARK_OK:
        return img + " The scene is dark by story, but every face is clearly and attractively lit."
    for a, b in BRIGHTEN:
        img = img.replace(a, b)
    return img + (" Lighting: bright and well lit like a working place, warm practical lamps and coloured screens"
                  " (or hard bright sunlight outdoors), strong colour, faces clearly lit; never a murky underlit frame.")


def bright_ref(r):
    b = r[:-4] + "-bright.jpg"
    return b if (REPO / b).exists() else r


def name(jid):
    return Path(JOBS[jid]["target"]).stem


def run_one(jid):
    if STOP.exists():
        return jid, "stopped-before-start"
    refs, missing = refs_for(jid)
    if missing:
        return jid, f"missing refs {missing}"
    note, img = parts(jid)
    ov = BASE / "overrides" / f"{jid}.txt"
    if ov.exists():
        img = ov.read_text().strip()
    img = brighten(jid, img)
    body = img.split("not CGI.", 1)[-1].strip()
    has_char = any("/characters/" in r for r in refs)
    if has_char and re.match(r"(Insert|Macro)", body) and "FRAMING:" not in img:
        img += (" FRAMING: this is an insert: only hands, cuffs and the object fill the frame; no face appears"
                " anywhere in the picture.")
        note += (" The character reference is ONLY for skin tone, hands, sleeves and costume details:"
                 " do not show the character's face.")
    xr = BASE / "overrides" / f"{jid}.refs"
    if xr.exists():
        refs = refs + [bright_ref(l.strip()) for l in xr.read_text().splitlines() if l.strip()]
    extra = BASE / "overrides" / f"{jid}.note"
    if any(r in WINDOW_REFS for r in refs):
        note += (" The windows in the set reference show a planet or moon: ignore that, in the new image "
                 "every window is completely pure black with nothing in it.")
    if extra.exists():
        note += " " + extra.read_text().strip()
    cmd = ["python3", str(WRAP), f"e01/{jid}", name(jid), img, "--no-style", "--ref-note", note,
           "--purpose", f"E01 still {jid}"]
    for r in refs:
        cmd += ["-i", r if r.startswith("/") else str(REPO / r)]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                       env={**os.environ, "CX_SCRATCH": str(BASE.parent)})
    res = {"rc": p.returncode, "out": p.stdout[-1500:]}
    try:
        res.update(json.loads(p.stdout.splitlines()[0]))
    except Exception:
        pass
    rl = (BASE / jid / f"{name(jid)}.run.log")
    rlt = rl.read_text(errors="replace") if rl.exists() else ""
    if p.returncode == 3 or re.search(r"usage_limit_reached|Too Many Requests|hit your usage limit", rlt):
        STOP.write_text(p.stdout + "\n" + "\n".join(l for l in rlt.splitlines() if "429" in l or "usage limit" in l.lower()))
    (BASE / "results").mkdir(exist_ok=True)
    (BASE / "results" / f"{jid}.json").write_text(json.dumps(res, indent=1))
    LOCK.acquire()
    d = load_log(); e = entry(d, jid)
    e["attempts"] += 1
    e["seconds"].append(res.get("seconds")); e["tokens"].append(res.get("tokens_used"))
    e["refs_used"] = refs
    if ov.exists() or extra.exists():
        e["prompt_changed"] = (ov.read_text().strip() if ov.exists() else "") + \
                              ((" | extra ref note: " + extra.read_text().strip()) if extra.exists() else "")
    save_log(d)
    LOCK.release()
    png = BASE / jid / f"{name(jid)}.png"
    if png.exists():
        review(jid, png, refs)
    return jid, f"rc={p.returncode} secs={res.get('seconds')} tok={res.get('tokens_used')}"


def review(jid, png, refs):
    from PIL import Image, ImageDraw
    im = Image.open(png).convert("RGB"); im.thumbnail((960, 540))
    chars = [r for r in refs if "/characters/" in r] or refs
    W = im.width + 300; S = Image.new("RGB", (W, max(im.height, 180 * min(3, len(chars)))), "black")
    S.paste(im, (0, 0))
    for k, r in enumerate(chars[:3]):
        t = Image.open(r if r.startswith("/") else REPO / r).convert("RGB"); t.thumbnail((300, 175)); S.paste(t, (im.width, k * 180))
    ImageDraw.Draw(S).text((4, 4), jid, fill="yellow")
    (BASE / "review").mkdir(exist_ok=True)
    S.save(BASE / "review" / f"{jid}.jpg", quality=85)


def cmd_run(ids):
    with ThreadPoolExecutor(2) as ex:
        for jid, msg in ex.map(run_one, ids):
            print(jid, msg, flush=True)
    if STOP.exists():
        print("USAGE LIMIT STOP:\n" + STOP.read_text())


def cmd_accept(jid, note):
    png = BASE / jid / f"{name(jid)}.png"
    tgt = REPO / Path(JOBS[jid]["target"]).with_suffix(".jpg")
    tgt.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-q:v", "2", str(tgt)], check=True)
    q = 2
    while tgt.stat().st_size > 1_500_000 and q < 8:
        q += 1
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-q:v", str(q), str(tgt)], check=True)
    acc = BASE / "accepted-png"; acc.mkdir(exist_ok=True)
    shutil.copy(png, acc / png.name)
    d = load_log(); e = entry(d, jid)
    e.update(status="accepted", file=str(tgt.relative_to(REPO)), jpg_bytes=tgt.stat().st_size)
    e["notes"].append(note); save_log(d)
    print("accepted", tgt, tgt.stat().st_size)


def cmd_reject(jid, note):
    png = BASE / jid / f"{name(jid)}.png"
    if png.exists():
        png.unlink()
    d = load_log(); e = entry(d, jid); e["status"] = "rejected-retrying"
    e["notes"].append("REJECTED: " + note); save_log(d)


def cmd_mark(jid, status, note):
    d = load_log(); e = entry(d, jid); e["status"] = status; e["notes"].append(note); save_log(d)


def cmd_allowance(label):
    files = sorted(glob.glob(os.path.expanduser("~/.codex/sessions/**/rollout-*.jsonl"), recursive=True),
                   key=os.path.getmtime, reverse=True)
    snap, f, nulls = None, None, 0
    for f in files[:30]:
        for line in open(f, errors="replace"):
            if '"rate_limits"' in line:
                try:
                    rl = json.loads(line).get("payload", {}).get("rate_limits")
                    if rl and rl.get("primary"):
                        snap = rl
                except Exception:
                    pass
        if snap:
            break
        nulls += 1
    fmt = lambda s: time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(s)) if s else None
    rec = {"read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "label": label,
           "source": os.path.basename(f), "source_mtime": time.strftime("%H:%M:%SZ", time.gmtime(os.path.getmtime(f))),
           "newer_rollouts_without_reading": nulls,
           "five_hour_used_percent": snap["primary"]["used_percent"], "five_hour_resets": fmt(snap["primary"]["resets_at"]),
           "weekly_used_percent": snap["secondary"]["used_percent"], "weekly_resets": fmt(snap["secondary"]["resets_at"])}
    d = load_log(); d["allowance"].append(rec); save_log(d); print(rec)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "run": cmd_run(sys.argv[2:])
    elif c == "accept": cmd_accept(sys.argv[2], sys.argv[3])
    elif c == "reject": cmd_reject(sys.argv[2], sys.argv[3])
    elif c == "mark": cmd_mark(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == "allowance": cmd_allowance(sys.argv[3] if False else sys.argv[2])
