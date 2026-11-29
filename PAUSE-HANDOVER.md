# Universe Undelivered — pause handover (29 Nov 2026)

**Status: PAUSED by the owner on 29 Nov 2026.** He may resume in 15 days to a month.
This file is the first thing a new session or agent should read. It says what the project is,
what we started with, what changed, where we stopped, the technical setup, where every file is
saved, and how to start again.

Written by the showrunner session. Facts come from the project's files and logs. Anything that
is an estimate or an opinion is marked as one.

---

## 1. The project in five lines

- **Show:** *Universe Undelivered*. **YouTube channel:** *Legends Overheard* (working title in
  older files: "Secret Universe").
- An original fiction series set in the real solar system. Earth's legends were never made up,
  they were overheard: the heroes of old stories are real people living out in space, and
  someone is deleting them from the official map. A broke courier ship, *The Unscheduled*,
  keeps getting pulled into their stories while delivering one mysterious parcel.
- Guests are public-domain characters from world literature and legend (Baron Munchausen,
  Princess Kaguya, Don Quixote, Nasreddin and others). Crew: Jax Vale, Dr Mira Sen, Lucía
  Ortega, PIP (the ship's computer), Han Seo-yeon, Idris al-Rahhal, Oyuna Tseren.
- Plan: Season 1 = 10 episodes of 22–26 minutes in two halves with a cliffhanger in the middle,
  plus 3–4 shorts per episode.
- Rule from the owner: free or in-house tools only, apart from subscriptions he already has.
  Nothing is published without his sign-off. **Nothing has been published. No YouTube channel
  was created by this session.**

## 2. Why it is paused

The owner's words on 29 Nov after the last sample: "this is not working correctly for now, and
we will need to pause this project for now."

The showrunner's reading (opinion): the story and sound side moved well, but the picture never
reached the quality the owner wants with free, in-house tools on a small machine.
- Photoreal moving people need a paid video generator (Google Flow met his bar; cost and a
  forced watermark ruled it out).
- In-house animation got cleaner with each pass, but it is limited "cut-out" animation: mouths
  step between drawn shapes, bodies move in simple ways, and it took about 3 hours 15 minutes
  of builder time to finish 37.5 seconds.

## 3. What we started with, what changed, where we reached

| When | What we tried | Owner's verdict |
|---|---|---|
| 27 Nov | Research baseline (v0.1), series bible, season plan, character bank (140 public-domain legends), footage audit | Premise and plan accepted |
| 27 Nov | Look tests: vector art and ink art | Both rejected. Wanted photoreal people matching real space footage |
| 27 Nov | Photoreal stills from the Codex CLI on his ChatGPT plan; cast masters made and approved | Cast approved and locked (17 characters) |
| 27 Nov | Episode 1 as a stills film (cold open rendered; 487-shot list; 65 stills) | Rejected: frozen pictures do not work, he wants real moving video |
| 27 Nov | Moving clips: free LTX-2.5 (1 clip a day), then Google Flow clips made by the owner | LTX not natural enough. Flow met the bar but costs too much and forces a watermark |
| 28 Nov | Free "archive film" format: old public-domain film in a viewer, NASA video, animated screens (4:52 sample) | Rejected: "doesn't sound that interesting" |
| 28 Nov | **Change of look: the cast become animation characters over real NASA video.** Tests 1 (painted cut-out), 3 (flat rig), 4 (combined) | Direction accepted; walk, mouths and smoothness criticised |
| 28 Nov | Decision to raise story and sound hard: scene study and playbook, episodes cut to 22–26 minutes, scripts reopened, new score and mix chain, in-house world instruments | New mix "sounds better" |
| 29 Nov | Sample 5 (2:42) with redesigned characters ("variant B") | Abrupt; Baron's voice too young; Mira's voice heavy |
| 29 Nov | Voices recast (Baron old sailor, Mira lighter) | **Approved** |
| 29 Nov | Sample 6 face tests, five passes: hands, mouth, eyes, the face sliding in two halves | "Much better… still not final, still lacks smoothness." A simpler cartoon style was tested and **rejected** ("back in the 90s or 2000s") |
| 29 Nov | **Sample 7** (37.5 s, customs desk scene, four passes, independent frame check passed with named caveats) | Project paused |

**Where each part stands**

- **Canon:** series bible, season 1 plan, writers' rulebook, scene playbook, character locks. Current.
- **Scripts:** Episodes 1 and 2 are rewritten for the 22–26 minute animated format, reviewed by
  independent critics and **locked** (`episodes/E01/script-v5.md`, 24:09; `episodes/E02/script-v5.md`,
  23:54). Episodes 3–9 are older 30–40 minute drafts that still need reworking. Episode 10 is
  not written. Nobody has heard a table read of the new scripts.
- **Voices:** Baron and Mira approved by the owner (references pinned in `production/voices/`).
  Jax and Noakes use Kokoro voices; other roles are not recast.
- **Music and sound:** code-composed score, in-house synthesised world instruments, effects and
  a mix chain. The owner liked the composed-music direction and said the newer mix sounds better.
  He has not given a verdict on sample 7's sound.
- **Picture:** only two characters (Jax, Mira) and one set (the customs hall) exist in the final
  animated design. The rest of the cast and all other places would need drawing.
- **Channel:** names chosen; channel kit written (`channel/CHANNEL-KIT.md`). The owner was to
  create the channel himself.

## 4. Technical setup

### 4.1 Machine and accounts
- **Cloud session:** Claude Code on the web. 4 vCPU, about 16 GB RAM, no GPU, about 70 GB of
  disk for the session. The machine is temporary: when the session is reclaimed, everything
  outside the Git repo is lost, including installed tools and logins.
- **Repo:** GitHub `saurabh19891989-hue/Universe-Series`, branch `claude/fervent-dirac-kbkcyh`.
- **Google Drive:** the owner's alumni.iitd account, folder **Universe Undelivered Series for
  YouTube** (id `1b128WbDC7xrUCYKpxGzg6PyYXZ_s4Z98`). The Drive connection takes files of at
  most 10 MB each from a cloud session, so the full archive is kept in GitHub instead.
- **Pictures:** OpenAI **Codex CLI 0.172.0** on the owner's ChatGPT **Plus** plan, signed in on
  the cloud machine by device code (`codex login --device-auth`, done by the owner; the login
  dies with the machine). Measured limits: about 200 pictures per 5-hour window, about 1,000 a
  week, about 44–56 s per picture. Runbook: `production/IMAGE-PIPELINE.md`. Wrapper:
  `production/tools/look/codex_image.py`. Usage log: `samples/look-codex/usage-log.json`.
- **Antigravity CLI** (Google AI Pro plan) was signed in as a second picture route; little used.
- **Secrets:** never in the repo, the chat, or environment variables set by an agent. Keys were
  saved by the owner as network secrets on the cloud environment (a Gemini key; a Hugging Face
  token for one video demo site). No paid API was used for production.

### 4.2 Which Claude models did what
| Role | Model | Work |
|---|---|---|
| Showrunner (main session) | Claude Fable 5.2 | Talks to the owner, rulings, canon, final look checks, approvals, all Git |
| Writers, builders, independent critics | Claude Opus | Outlines, scripts, punch-up, scoring, animation building, frame-by-frame QA |
| Mechanical | Claude Sonnet | Downloads, manifests, credits, subtitles, packing |

Rules that worked: one builder per job; every script and every finished sample gets a second
agent who did not make it; agents cannot hear, so audio is never called good by an agent;
subagents do not run Git. Lesson learnt: judge faces and hands on full-size frames, never on
contact sheets, and put an independent frame-level critic in front of the owner (it caught
blocking faults three times).

### 4.3 How the video is made (final method, "painted variant B")
1. **Designs:** every character, set and prop has one approved master picture. New pictures
   are always made as edits of the master so faces never change.
2. **Face rig:** per character and angle, one 3×3 **mouth chart** (9 speech shapes), one
   in-between mouth chart, and one 3×4 **eye chart**, each generated as a single picture so the
   cells match. Charts are aligned once and frozen. Only lips, teeth and tongue come from the
   mouth chart; jaw and cheeks are the base drawing warped vertically; brows and moustaches
   always come from the base drawing.
3. **Lip-sync:** timing from **Rhubarb Lip Sync** (MIT) run on the dialogue stems; mouths held at
   least 2 frames, one drawn in-between on big changes, hard cuts only (never a fade between
   two drawings).
4. **Body:** three layers (body, hair, face) with breathing and a small lag; arms are rigid
   pieces cut from the character's own drawing and moved on every frame; blinks are drawn
   steps; gaze changes overshoot and settle.
5. **Backgrounds:** real NASA video keyed into windows or used full frame (sources, credits and
   licences logged in `assets/`), plus drawn sets.
6. **Render:** Python (OpenCV, NumPy) writing frames to ffmpeg. 1920×1080, 24 fps, H.264
   (libx264, CRF 17), motion blur by averaging sub-frames on fast-moving layers. About 64
   CPU-seconds per second of video. Review copies are 1280×720.
- Code: `production/tools/toon/` (latest: `s7.py`, `s7_pieces.py`, `s6_face2.py`,
  `s6_facetest2.py`, `s7_check.py`). Notes: `production/TOON-FORMAT.md`,
  `production/ANIMATION-FORMAT.md`. Final shot list: `episodes/E01/sample7-shotlist.json`.
- Earlier engines kept for reference: stills edit engine (`production/tools/edit/`), archive
  format (`production/tools/archive/`, `production/ARCHIVE-FORMAT.md`), simple cartoon style
  (`production/tools/toon_simple/`, rejected).

### 4.4 How the audio is made
- **Voices:** **Chatterbox-Turbo** (MIT) cloning a pinned 10-second reference that was designed
  with **Qwen3-TTS VoiceDesign** (Apache-2.0): Baron = `BARON_D3`, Mira = `MIRA_D2`. Jax and
  Noakes use **Kokoro** (Apache-2.0; voices am_puck and bm_daniel). No real person or existing
  character is imitated. Code: `production/tools/voice/`. Notes: `research/tooling/voice-upgrade.md`.
- **Music:** composed in code (`production/tools/music/`), rendered with our own sampler from
  CC0 instrument libraries (VCSL, FreePats) and with instruments we synthesise ourselves
  (`worldsynth.py`: sitar, veena, tanpura, santoor, tabla, bansuri, duduk and others).
- **Effects and mix:** `production/tools/sfx/`; shot lists with `"mix_version": 3` get the voice
  chain and speech-band ducking. Target −16 LUFS, true peak at or below −1.5 dBTP, 48 kHz.
  Sources and licences: `assets/audio-sources.json`.
- Review files are AAC in MP4 or MP3.

### 4.5 Story method
`canon/WRITERS-RULEBOOK.md` and `canon/SCENE-PLAYBOOK.md` (29 scene engines; three signature
scenes per episode, one marked as a short). Each episode mixes at least three sources from at
least two cultures. Runtime model: 184 words a minute plus allowances.

### 4.6 Measured capacity (`production/CAPACITY.md`)
At the sample 7 level of finish: about 15 pictures and 3–4 builder-hours per finished minute
when characters and sets exist; a 24-minute render pass takes about 6.5 hours. Estimate: about
one episode a week, slower at first. Not proven beyond a 2:42 sample.

### 4.7 Software to reinstall
See `production/ENVIRONMENT.md` and `production/env/` (package lists for each Python
environment, tool versions, model names, and where the scratch path is hard-coded).

## 5. Where everything is saved

**GitHub holds everything** (owner's decision, 29 Nov: if it is all in the repo, a second copy on
Drive is not needed). Repo `saurabh19891989-hue/Universe-Series`, branch
`claude/fervent-dirac-kbkcyh`.

| In the repo | What it is |
|---|---|
| `CLAUDE.md`, `PAUSE-HANDOVER.md`, `STATUS.md` | Rules, this handover, the full running log |
| `canon/`, `episodes/`, `research/`, `channel/` | Bible, season plan, scripts, reviews, research, channel kit |
| `production/` | All code (`production/tools/`), pipeline notes, pinned voice references, software list (`ENVIRONMENT.md`, `env/`) |
| `assets/` | Footage and audio source logs with credits and licences; approved pictures |
| `samples/` | Every review sample made: video (`samples/e01/`), voices, music, sound, look tests. The last one is `samples/e01/E01-sample7-720p.mp4` |
| `archive/pause-2026-11-29/working-assets/` | Files that used to live only on the cloud machine: character art, mouth and eye charts, rigs, arm pieces, dialogue and sound stems. Laid out by their path in the scratch folder, so copying them into a new scratch folder restores the working state |
| `archive/pause-2026-11-29/masters-1080p/` | Full-size masters of the last samples (files over 90 MB are in parts) |
| `archive/pause-2026-11-29/README-RESTORE.md`, `MANIFEST.tsv` | How to restore, and checksums |

**Google Drive** (owner's alumni.iitd account), folder *Universe Undelivered Series for
YouTube* (id `1b128WbDC7xrUCYKpxGzg6PyYXZ_s4Z98`), is a convenience copy only:

| Folder | What is in it |
|---|---|
| `00-START-HERE (project paused 29 Nov 2026)` | This handover as a document, and the final sample to watch |
| `01-samples-for-review` | A few early review files |
| `02-episodes`, `03-channel-kit` | Empty or early files: no finished episode exists |
| `04-locked-cast-masters` | 14 photoreal cast masters from 27 Nov (that look is retired; kept for reference) |
| `05-backups-not-in-github` | Some large NASA plates put there earlier |

**Not saved (re-downloadable or rebuildable):** voice and speech models (about 10 GB), Python
environments, CC0 instrument libraries (about 3 GB; sources logged), raw NASA downloads and
the public-domain film vault (about 9 GB; every source URL is logged in `assets/`), old
renders and caches. Logins (Codex, Antigravity) are never saved and must be redone.

## 6. How to resume

1. Start a new Claude Code cloud session on the GitHub repo and branch above. Read `CLAUDE.md`,
   this file, then the last sections of `STATUS.md`.
2. Ask the owner first: is the goal still the same, and does the "free and in-house only" rule
   still stand? The answer decides the route (see section 7).
3. If continuing the animated route: the owner signs in to Codex once
   (`bash production/tools/setup/codex_setup.sh`, then the device-code login); reinstall per
   `production/ENVIRONMENT.md`; copy `archive/pause-2026-11-29/working-assets/` into the new
   session's scratch folder (see its `README-RESTORE.md`); repoint the scratch path in the
   tools (`production/ENVIRONMENT.md` lists where).
4. Re-render sample 7 with `production/tools/toon/s7.py` to prove the setup works before
   building anything new.
5. Then: the 2 to 2.5 minute sample the owner had asked for before pausing, or whatever he
   chooses.

## 7. Open decisions when the project restarts (showrunner's suggestions, not decisions)

- **Picture route.** Three honest options: (a) keep the painted in-house animation and accept
  its limits, investing in reusable rigs and gesture presets; (b) allow a paid video generator
  for the character shots only, with everything else in-house (the Flow clips met the owner's
  bar); (c) change the format so it needs less character animation (for example narrated,
  with NASA footage and animated screens leading).
- **Scope.** A shorter first product (5–8 minute episodes or shorts first) would prove the
  pipeline at a fraction of the cost of a 24-minute episode.
- **Rest of the cast** must be redrawn in the animated design before any full episode.
- **Episodes 3–9** need reworking to the 22–26 minute format; two continuity fixes are listed in
  `STATUS.md` (Seo's mother in E03; who cut Lucía's fuel line, E02 against E06).
- **Capacity.** A higher picture allowance or a larger machine changes the maths in
  `production/CAPACITY.md`.

## 8. Standing rules (full list in `CLAUDE.md`)

- Replies to the owner short and plain: say what was checked and what was not.
- Guests must be public domain; no look-alikes of film or TV designs; no copied dialogue or
  music; no deity or worshipped figure as a comic character.
- Footage only with logged source, credit and licence; original audio stripped; no NASA or ESA
  logos on fictional things.
- No AI-disclosure wording in episodes or channel copy; YouTube's own synthetic-content
  question is answered truthfully at upload.
- Never ask the owner to paste keys or passwords into the chat.
