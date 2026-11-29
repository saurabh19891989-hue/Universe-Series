# STATUS — Universe Undelivered (was: Secret Universe)

> **PAUSED by the owner on 29 Nov 2026.** Start with `PAUSE-HANDOVER.md`. The newest entries
> are at the bottom of this file.

Last updated: 2026-11-27 (session 1)

## Done
- v0.1 research saved in `research/v0.1/`.
- Owner decisions (27 Nov): free tools first, then cost of paid; showrunner picks guests;
  storage on Google Drive (alumni.iitd account); music is global, references are guidelines;
  story may be improvised freely; owner creates the YouTube channel.
- Drive folder `Secret-Universe-Series` created with 3 subfolders (ids in CLAUDE.md).
- Drafted: `canon/SERIES-BIBLE.md` v1.0, `canon/season-01.md` (10 episodes),
  `canon/WRITERS-RULEBOOK.md`, `CLAUDE.md`, `production/tests/TEST-BRIEF.md`.

## Owner decisions on samples
- Music (27 Nov): composed-by-us route approved (A1, A4, A5 liked). AI-generated music rejected; dropped.
- Audio (27 Nov): ElevenLabs NOT needed. All audio is made in-house: composed score, our own
  sound effects, and voices from the free engines under test (Gemini voices on the Google credit
  remain an option if the owner wants them after hearing the free samples).
- Owner has a Google Cloud
  account with $300 credit on the saurabh19891989 gmail account for Gemini voices and Nano Banana images.
- Laptop link approved; laptop folder `Secret-India-Research` listed but not yet offered to cloud sessions.

- Look (27 Nov): owner rejected BOTH still-B (vector) and still-C (ink art). Direction is
  photoreal people, ships and sets that match the real footage. Cast must look global, not
  mostly Indian. Free image routes judged too slow and inconsistent to rely on.
- Stories (27 Nov): mix several real literary and mythic sources from different cultures per
  episode, read from the original texts; inspiration, never scene-by-scene copying.
- Gemini: the AI Studio key's project is on the free tier (image quota zero); owner is sorting
  out how to use the $300 Google Cloud credit. Voices work on the free tier.

- Audio (27 Nov, later): owner listened; voices "pretty good for now" and said to continue with
  the A1–A5 composed music direction. Showrunner's reading: free voices (Kokoro / Pocket TTS)
  are acceptable as the working voices; Gemini voices stay as the upgrade under test.
- Episode 1: outline approved by showrunner with changes; full script being written
  (`episodes/E01/`).

- TOOLS RULE (27 Nov, final for now): free tools or in-house work ONLY for ongoing production.
  No paid subscriptions or per-episode API spend. The $300 Google credit is temporary and must
  not become a dependency; at most a one-time booster (e.g. building a reusable image library)
  if a test shows it can be spent at all. Gemini voices and Nano Banana are therefore not the
  production route. Voices: Kokoro (local, Apache-2.0). Music and sound: composed in-house.
  Pictures: open models we run ourselves or free community services.

- TOOLS DECISION REOPENED (27 Nov, latest): owner will decide between free-only, one-time use of
  the $300 credit, or ongoing spend AFTER seeing the Vertex photoreal test
  (`samples/look-vertex/`). Vertex AI works on project project-6153920b-b099-4ae9-b90 with a
  1-hour access token from the owner's laptop (network secret on aiplatform.googleapis.com;
  send header x-goog-user-project). Whether it bills the credit is unconfirmed.
- Episode 1: script-v3 (critic fixes applied) awaiting showrunner read, then table-read.

- Vertex photoreal test (27 Nov): 7 images made (test + 6 crew portraits), all photoreal;
  Jax held the same face when the first image was passed as reference. Then Google refused
  with HTTP 403 "Access requires an eligible paid billing account in a supported region" —
  the trial-credit account is not enough. Not tested: consistency across many shots,
  mouth/blink edits, sets, ship, two-shots. Library estimate: ~430 images, ~$22 one-time.
  Owner to decide: free-only / fix billing and use credit or pay / ongoing spend.
- Episode 1: showrunner read script-v3 in full and approved it for the table-read.
  Table-read audio (Kokoro) being built in `samples/tableread/E01/`.

- Google credit, settled (27 Nov, from the owner's billing console): the Welcome credit started
  on 27 Nov 2026, so Vertex AI is excluded from it (rule for trials started on or after 16 Nov
  2026); AI Studio is excluded too. The credit cannot pay for Gemini images or voices by any
  route. The 7 test images (~$0.35 estimate) may post as a real charge; nothing shows yet.
  No further Vertex or paid Gemini calls without the owner's say-so. The credit may still be
  usable for ordinary Google Cloud machines (untested idea: rent a large CPU machine there to
  run open image models faster).
- Owner wants to see the free photoreal round (`samples/look-real/`) before deciding on tools.

- IMAGE ROUTE UNDER TEST (27 Nov, latest): OpenAI Codex CLI 0.172.0 installed on the cloud
  machine and logged in with the owner's ChatGPT Pro subscription by device code (login lives
  only on this machine; redo with `codex login --device-auth` in a new session). Built-in image
  generation (`codex exec`, reference images via `-i`) made a photoreal Jax in 56 s with no API
  charge; it draws on the plan's Codex allowance. Character test running, capped at 40 images:
  `samples/look-codex/`. OpenAI terms on scripted use and commercial use NOT yet read.
- Free alternatives researched: Cloudflare Workers AI (FLUX.2 klein 4B, Apache-2.0, reference
  images, ~70–95 free images/day), Kaggle, Modal. See `research/tooling/free-photoreal-routes.md`.

- CODEX IMAGE ROUTE CONFIRMED (27 Nov): owner chose it. 30-image test: photoreal, and one
  reference keeps a character consistent. Runbook: `production/IMAGE-PIPELINE.md`; looks:
  `canon/CHARACTER-LOCKS.md` (8 masters at TEST status, awaiting the owner's casting approval).
  Weekly Codex allowance was 88% used before the test and 90% after; it resets 2 Dec 17:30 UTC
  (owner says they can reset it). Login automation: one-tap device login per session for now.
- Episode 1 table-read delivered to the owner (31:36, `samples/tableread/E01/`); awaiting feedback.

- CAST APPROVED (27 Nov): owner approved Jax, Baron, Chichikov, Seo, Oyuna and PIP — masters
  LOCKED in `assets/`. Mira and Lucía to be redone younger. Owner: prioritise Episode 1 but
  keep building the whole library; owner resets the Codex allowance when a limit is hit.
- Running: library builder (`assets/`, `samples/library/`) and Episode 1 shot list
  (`episodes/E01/shotlist.json`). New session: run `bash production/tools/setup/codex_setup.sh`.

- PARALLEL PRODUCTION (27 Nov, owner asked for speed) — ten jobs running:
  | Job | Output |
  |---|---|
  | Image library (Codex; Ep 1 first, then whole cast) | `assets/`, `samples/library/` |
  | Ep 1 shot list | `episodes/E01/shotlist.json` |
  | Edit engine + cold open render | `production/tools/edit/`, `samples/e01/` |
  | Ep 1 data visuals (screens, map, title) | `production/tools/datavis/`, `samples/e01/datavis/` |
  | Ep 1 NASA plates download + credits | `assets/e01-plates.json` |
  | Ep 1 score cues | `samples/e01/music/` |
  | Ep 1 sound effects | `samples/e01/sfx/` |
  | Ep 1 final dialogue stems (recast for distinct voices) | `episodes/E01/dialogue-conform.json`, `samples/e01/dialogue/` |
  | Ep 2 outline (stops for showrunner ruling) | `episodes/E02/outline.md` |
  | Channel launch kit (names, copy, trailer script) | `channel/CHANNEL-KIT.md` |
  Shared large media: scratchpad `e01/` (plates, datavis, sfx, music, dialogue, renders) — not in git.
  Drive: approved masters in `04-locked-cast-masters` (id 1UR4BaNbE6KNyXL6oktr1-oJrzqZ5DW63).

- STORAGE FACTS (27 Nov): GitHub holds everything in the repo (text, tools, approved image
  JPGs, small samples). Lost when the cloud machine is recycled: everything under the
  scratchpad (installed tools, sample libraries, NASA plates, WAV masters, per-line audio,
  renders, PNG originals) and the Codex login — all rebuildable from scripts except AI images,
  which is why approved images are committed as JPG. The Drive connector refuses files over
  10 MB, so large media needs rclone (owner authorises once; token entered by the owner as an
  environment variable; works from the next session) or the laptop. Owner raised the Codex
  parallel limit to 4 jobs.

- Episode 2 (27 Nov): outline approved by showrunner with rulings (Baron stays in the Valley;
  Kaguya pays the bank, crew owe her an impossible task; "You've worn one before" kept; PIP
  loses the oldest parcel label; the moon-lady reference cut to a wordless voice). Full script
  being written: `episodes/E02/script.md`. Then punch-up, critic, revision as for Episode 1.
- Episode 1 shot list: 484 shots, 35:13, 177 new image jobs; being rebuilt with rulings
  (full 16:9, act-break footage bumpers, five mouth patches) and a prioritised
  `episodes/E01/image-jobs.json`. New Mira/Lucía and three Ep 1 faces sent to owner for approval.
- Channel kit done: `channel/CHANNEL-KIT.md` (recommended name "Secret Universe Series").

- Episode 1 stills (27 Nov): shot list rebuilt — 487 shots, 35:31, 192 image jobs (53 / 89 / 50
  by priority) in `episodes/E01/image-jobs.json`. Stills runner started (2 Codex jobs; library
  builder capped at 2, stops after Episode 1 sets and props). Stills are kept in git as JPG
  (`episodes/E01/stills/`, log `stills-log.json`) because AI images cannot be regenerated
  identically. Mira/Lucía jobs run last pending the owner's approval of their new masters.

- OWNER DIRECTION 27 Nov (evening): (1) more, more interesting channel names — being generated
  (`channel/NAME-OPTIONS.md`); (2) speed above all — owner asked for 20 episodes live tonight;
  showrunner told the owner plainly this is not possible and gave real numbers; scripts for
  episodes 2–5 are being written in parallel; (3) no AI-disclosure wording in episodes,
  descriptions or channel copy — removed. SHOWRUNNER POSITION: YouTube's own "altered or
  synthetic content" upload setting is a declaration to YouTube about realistic-looking
  synthetic footage; the showrunner will not tick "no" on the owner's behalf and has told the
  owner so; the owner decides at upload; (4) Sun Wukong ruling accepted; (5) varied, colourful
  places, not mostly the ship; (6) Noakes, Temi, Mamani approved and LOCKED; Mira and Lucía to
  be redone again, more glamorous, Lucía slimmer — three candidates each being made;
  (7) brighter pictures — style line revised in the image runbook.
- LAPTOP: not connected. `DESKTOP-TUA5BIM` still does not offer any folder to cloud sessions,
  so rclone on the laptop cannot be used from here.
- Sound effects for Episode 1 done: 112 synthesised effects, index and mixing note in
  `samples/e01/sfx/`, generators in `production/tools/sfx/`.

- CAST COMPLETE FOR EPISODE 1 (27 Nov, late): owner chose Mira candidate 3 and Lucía candidate 2
  — LOCKED as masters (older versions kept in `old-v2/`); their reference sets are being rebuilt.
  Owner agreed that YouTube's own synthetic-content setting is answered truthfully at upload.
  Channel/series name still to be chosen by the owner from `channel/NAME-OPTIONS.md`.

- **CODEX USAGE LIMIT HIT (27 Nov, ~16:35 UTC).** Exact message: "You've hit your usage limit.
  Upgrade to Pro, visit https://chatgpt.com/settings/usage to purchase more credits or try
  again at 7:25 PM." 5-hour window resets 19:25 UTC; WEEKLY allowance at 99%, resets 2 Dec
  17:30 UTC. All image generation stopped; owner informed and will reset. To resume: library
  builder (finish Mira/Lucía reference sets from the new masters, then write the line
  MIRA-LUCIA-REFS-READY in `assets/LIBRARY-INDEX.md`; Arakawa master; customs crawler; Lucía
  suit from new master) and the Episode 1 stills runner (`episodes/E01/stills-log.json` says
  which jobs remain). Library so far: 91 accepted images; steps 1–5 done; Idris, Voss, Cass
  PROPOSED (need owner approval; Idris looks too close to Jax); 13 bright set versions made.

- NAMES DECIDED (27 Nov): channel **Legends Overheard**, show **Universe Undelivered**. Title
  card being remade. Owner is creating the YouTube channel with another agent
  (`production/prompts/PROMPT-youtube-channel-agent.md`) and starting a laptop bridge session
  (`production/prompts/PROMPT-laptop-bridge-session.md`) that will message this session.
  Do NOT call request_computer_folder: it would cut this session's link to the owner's other
  sessions, and the laptop offers no folder to cloud sessions anyway.
- Codex allowance reset by the owner (27 Nov, ~16:50 UTC); library builder and stills runner resumed.
- Episode 1 NASA plates: 34 usable (7 videos, 27 stills) in scratchpad `e01/plates/`, manifest
  `assets/e01-plates.json`; 8 SVS items blocked (403) — to be fetched by the laptop bridge.

- CODEX LIMIT RULE CHANGED (27 Nov, late): next time the limit is hit, wait for the time it
  shows and resume automatically; do not ask the owner to reset.

- MODEL OVERRIDE (27 Nov night): owner asked to prioritise Fable for all new agents until
  Saturday 07:30 India time (assumed), then return to the Opus/Sonnet hierarchy. A scheduled
  reminder fires at that time.
- Scripts: E01 final; E02 with critic; E03, E04, E05 in punch-up; E06–E09 being drafted (Fable).

- **CODEX IMAGE LIMIT HIT AGAIN (Fri 27 Nov 17:15 UTC)** — a separate 24-HOUR IMAGE limit:
  `usage_limit_reached`, `limit_window_minutes: 1440`, resets **Sat 28 Nov 14:52 UTC**. The
  error reports `plan_type: "plus"` — the owner should check the Codex login is on the Pro
  account. Per the owner's rule we WAIT; a wake-up is scheduled for 14:57 UTC to resume.
  5-hour was 65% and weekly 10% at the stop, so the daily image cap is the binding limit:
  roughly 150–170 images per 24 hours observed. Wrapper `codex_image.py` now detects it.
- Episode 1 stills: 65 of 192 accepted — ALL 53 priority-1 (cold open and Act 1) done;
  12 of 89 priority-2; 0 of 50 priority-3. Sheets: `samples/e01/stills/sheet-01..03.jpg`.
  Watch-list: Mira's ink-stained fingers read as purple nail tips (J019, J022, J044); Lucía has
  forearm tattoos in J016 that are not in her master; Mira's suit plate J061 has bare hands;
  `mira/ref-glass-screen.jpg` shows a crowd.
- Scripts (Fri night): E01 final; E02 in revision; E03, E04, E05 with critics; E06–E09 being drafted.

- Library builder also stopped on the 24-hour image limit (17:15 UTC Fri). Since the reset it
  accepted 57 images: Mira/Lucía reference sets complete; customs crawler; window fixes;
  Arakawa ×2, Idris ×2 (sheet `samples/library/approve-cast-2.jpg`); Seo/Oyuna angles;
  expressions for Jax, Mira, Lucía, Baron; Episode 2 PROPOSED cast and five places
  (`samples/library/approve-e02.jpg`). Still to make for Episode 2 after the reset: shuttle
  wreck (exterior, cockpit), Steadfast bridge, Valley's edge, and props (feather robe, forged
  branch, invoice, flasks, jars of sighs, docket, envelope, Seo's photo, Voss letter, drone).
  Owner to pick: Arakawa, Idris, Kaguya, Astolfo; approve Voss, Cass, Episode 2 places.

- EDIT ENGINE DONE (Fri 27 Nov night): `production/tools/edit/` (render.py, SCHEMA.md). Cold open
  v1 rendered (86 s; review copy `samples/e01/E01-coldopen-v1-review.mp4`, sent to owner) —
  a proof made before final stills/stems existed. Measured ~19 CPU-seconds per second of video:
  a 35-minute episode is about 3.7 h on 3 free cores. Master would be ~6 GB per episode.
  Now running: Act 1 assembly from the real shot list, stills, stems, score, sfx, datavis
  (`episodes/E01/act1-edit.json`, review parts in scratchpad `e01/renders/review/`).
- Data visuals done (`production/tools/datavis/`); bank logo being replaced (the yellow smiley
  is a protected mark). Laser map uses real LOLA data (PGDA product 78).
- Disk: cleared old look-test models; ~33 GB free.

- CAST AND EPISODE 2 LOOK APPROVED (Fri 27 Nov night): owner chose Kaguya 1, Astolfo 2, Arakawa 2,
  Idris 2; approved Voss and Cass; approved the five Episode 2 places. All LOCKED in
  `canon/CHARACTER-LOCKS.md` and `assets/`. To do when images resume: brighter Voss from his
  master; mask scenery out of Idris's and the bareheaded Baron's windows; reference sets for
  Idris, Arakawa, Kaguya, Astolfo.

## Research sprint results
| Job | Status | Output |
|---|---|---|
| Character bank | Done: 140 legends with rights and care notes | `research/characters/` |
| Footage audit | Done: 376 assets, 288 verified; SVS clips unverified | `assets/candidates.json`, `research/locations/` |
| Free voices | Done; owner chose Gemini voices instead | `samples/voices/` |
| Free music | Done; composed route approved; v2 upgrade running | `samples/music/` |
| Free look | Done; ink-art style (still-C) is the target, vector humans rejected by showrunner | `samples/look/` |
| Paid costs, upload, Drive | Done | `research/tooling/` |
| Gemini voices test | Running | `samples/voices/gemini/` |
| Nano Banana character test | Running | `samples/look-gemini/` |

Gemini API key is saved as a network secret on the Default environment
(host generativelanguage.googleapis.com, header x-goog-api-key; send a placeholder value).

## Next
1. Reconcile bible and season 1 with character-bank rights and footage verdicts.
2. Showrunner looks at look-test images; owner listens to voice and music samples.
3. Owner approves or redirects: premise, cast, look, sound, free vs paid.
4. Episode 1: outline → ruling → script → punch-up → critic → table-read for owner.

## Waiting on the owner
- Read the premise in `canon/SERIES-BIBLE.md` sections 1 and 6 (the Jax secret) and say yes/no.
- Listen/look at samples when they land.
- Create the YouTube channel (kit to follow in Drive `03-channel-kit`).

## Not yet solved
- Moving multi-GB finished videos from the cloud machine to Drive (connector handles small
  files only; rclone needs a one-time authorisation). See `research/tooling/` when it lands.
- Upload route to YouTube (API from server vs Chrome on the laptop as on Secret India).

## 27 Nov, evening (later)
- **Episode 2 script LOCKED** (`episodes/E02/script-v3.md`, 4,072 spoken words, about 35:40).
  Showrunner read all dialogue. Dialogue audio and shot list are being built.
- **Episode 5 critic back** (ready after fixes); rulings recorded at the end of
  `canon/season-01.md` (READ stamps, label one, Ilse, gates, Lupin's favour); revision to v3 running.
- **Episode 7 first draft done**; punch-up running. Episodes 6, 8, 9 drafts and critics on 3, 4 running.
- **Episode 1 production dialogue done** (voices only, 27:13): four review MP3s sent to the owner
  in chat and in `samples/e01/dialogue/`. Nobody has listened yet. Bank is now "Brindlelark" with
  our own lark logo (name web-searched only, no trademark-register check).
- **Six new locked masters** (kaguya, astolfo, arakawa, idris, voss, cass) copied to Drive
  `04-locked-cast-masters`.
- **Drive connector limit is now about 3 MB per file** from this session (was 10 MB). Three of the
  four dialogue MP3s (parts 1, 2, 4) did not upload; part 3 did. New review audio is cut into
  parts under 2.9 MB.

## 27 Nov, late evening — FORMAT UNDER REVIEW (owner)
- **Owner rejected the stills-only format** after the cold open: he wants real moving video —
  moving people, moving pictures, vibrant moving space footage — "real movie like". He asked for a
  new one-minute sample to judge BEFORE other picture/edit work continues. Stopped: Episode 1
  Act 1 stills assembly, Episode 2 shot list (both built on the stills format). Scripts continue.
- **Model use:** back to the normal hierarchy now (owner). No subagents on Fable.
- Motion routes checked from this machine: Codex has no video feature (animation flag is "under
  development", off). Free Hugging Face video spaces (LTX-2.5, LTX-2.3, Wan 2.2 image-to-video)
  are reachable but the anonymous allowance is used up; a free Hugging Face token is needed.
  25 real NASA videos are already on disk (Artemis I/II, LRO) for moving space footage.
- **Moving video works (27 Nov, ~17:52 UTC).** Owner saved a free Hugging Face token (network
  secret for host `lightricks-ltx-2-5.hf.space`, Default environment). `scratchpad/motion/i2v.py`
  turns an approved still into a 5-second 1472x832 moving clip in about 31 s with the open model
  LTX-2.5; first test `samples/motion/test1-jax-moving.mp4` (Jax bites and chews; face holds;
  black window stays black). Daily allowance on the free token is small and not yet measured.
  A builder is remaking the Episode 1 cold open with every shot moving, plus real NASA video.
- **Free allowance measured (27 Nov, 17:58 UTC): one 5-s clip per day.** The next call was refused
  ("272s requested vs. 105s left ... Try again in 23:53:41", reset ~17:52 UTC 28 Nov). Max 5 s per
  clip. Interim cut `E01-coldopen-v2-motion` moves only where real NASA video, the one Jax clip and
  the animated screens are; the other shots are still stills (marked `motion_pending`). The 10
  remaining clips are queued in `scratchpad/mv/gen_queue.sh`; details `production/MOTION-PIPELINE.md`.
  Needs a showrunner/owner ruling on how to get ~10 clips per episode (see that file).
- First drafts of Episodes 6, 8, 9 and the Episode 4 critic review are on disk. Next writing
  steps (punch-ups 6/8/9, revisions 3/4, finale) wait until the owner has judged the new sample;
  they run on Opus.
- **Owner's verdict on cold open v2 (27 Nov night):** frozen shots do not work at all; the LTX
  clip is not smooth or natural enough; none of the five routes offered is acceptable; check the
  Gemini route (subscription, like Codex). Research is in
  `research/tooling/video-generation-routes.md`. Waiting on the owner: run the six-clip test in
  Google Flow (`samples/motion/flow-test/`), and decide on the Antigravity CLI login test.
- **Antigravity CLI test done (27 Nov, 18:50 UTC):** signed in on the owner's Google AI Pro plan.
  No video capability (confirmed directly). It does make pictures from a reference
  (`samples/look-agy/`), a possible second picture route beside Codex. Details in
  `research/tooling/video-generation-routes.md`. Owner is making the six Flow test clips himself.
- **Flow/Omni test clips received and checked by frames (27 Nov night):** quality is the first
  that meets the owner's "real movie" bar: natural motion, faces hold, lip-sync works with Omni's
  own voice. Visible star watermark is forced for India accounts. Next: owner runs the 12-clip
  cold open pack (`samples/motion/flow-coldopen/`); showrunner cuts the full moving cold open.
  Decision after that: Google AI Ultra plan and who operates Flow. Results in
  `research/tooling/video-generation-routes.md`.
- **Flow automation (27 Nov night):** owner wants Flow automated. Not possible safely on the cloud
  machine (no safe Google sign-in here). Route: laptop Claude session operating Flow in the
  owner's own Chrome — prompt in `production/prompts/PROMPT-laptop-flow-operator.md`. Waiting on
  the owner to start that session and paste the prompt.

## 28 Nov — owner's new direction: free, in-house, archive footage
- Owner: paid video costs too much. Make videos free, with maximum work in-house (story, script,
  dialogue, screenplay) and footage from archives. He supplied a research memo (hybrid paid
  routing by shot class; and a free "archive comedy-drama" format with a comm card showing the
  speaker's portrait and a waveform) and two mock-up clips (made with a video generator, so they
  show the layout idea, not real archive film).
- Asked for: (1) a check of the memo's cost figures; (2) a first 5-minute sample in the free
  archive format, to see and hear, before deciding the route.
- Running: price check (Sonnet) → `research/tooling/cost-research-check.md`; sample builder
  (Opus) → `samples/e01/E01-archive-sample-*.mp4`, notes in `production/ARCHIVE-FORMAT.md`,
  footage log in `assets/archive-vault.json`.
- Showrunner's direction for the format: every episode is "PIP's file on the case"; archive
  clips are exhibits with PIP's dry filing slates; 4:3 film sits in PIP's Archive Viewer; real
  NASA video full-screen; the six Omni clips we already own appear as ship-camera feeds.
- Flow automation on the laptop and all paid-video questions are parked until the owner has
  judged this sample.

- **Done (28 Nov):** price check committed. Archive sample built: 4:52 of Episode 1 (cold open,
  title, scenes 1–5), `samples/e01/E01-archive-sample-720p.mp4` (27 MB) and `-480p.mp4` (11 MB);
  shot list `episodes/E01/archive-sample-shotlist.json`. On screen: 181 s old film in the
  viewer (52 cuts, 23 films), 49 s animated screens, 23 s ship-camera clips, 19 s NASA video,
  20 s titles. Vault: 36 films, 2.7 GB, all public domain by their own metadata (Prelinger) or
  US pre-1931 (Library of Congress), logged with source, sha256 and ranges used. Loudness
  −16.3 LUFS. Showrunner checked: contact sheet, frames, licence log, no frozen stretch over
  1.5 s except the sources slate. NOT checked: sound (nobody has listened), full playback.
- Known weaknesses: ~60% is black-and-white film in a box; our cast never acts on screen (still
  portraits on cards only); little colour; some slates too short to read; ship clips repeat.
- **Waiting on owner:** watch and listen to the sample, then choose the route.

## 28 Nov (evening IST) — owner rejects the archive format; animation route under test
- Owner: archive sample "doesn't sound that interesting" (60% black-and-white in a box, cast
  never acts). New idea from the owner: real NASA video as the main background, animated scenes
  and the ship on top of it, more animated ship screens, old films only in between. Asked
  whether animation can be made in-house on our machine.
- Machine check (14:15 UTC): container restarted (uptime 2 min) but the disk is intact: Codex
  CLI logged in, Antigravity CLI logged in, scratchpad 25 GB (707 dialogue stems, renders,
  36-film vault, voice model), repo clean. No new logins or installs needed.
- Running: (1) Opus builder — 60–75 s animated test of the Episode 1 cold open, cut-out
  characters with lip-sync from our stems over real NASA video, two looks (illustrated main,
  one photoreal cut-out shot) → `samples/e01/E01-animation-test-720p.mp4`, notes
  `production/ANIMATION-FORMAT.md`. (2) Sonnet benchmark — can a free, commercially usable
  model make a photoreal face talk on CPU → `research/tooling/cpu-talking-face-benchmark.md`.
- The scheduled "resume Codex stills" reminder was deleted: no large stills run until the
  format is decided. Codex daily limit resets ~14:52 UTC 28 Nov; still to confirm whether the
  login is on the Pro plan (the limit error said "plus").
- **Owner decision (28 Nov):** cast become animation characters, in whatever original style
  works best with our in-house tools; real NASA video is the main background. CLAUDE.md
  updated; the photoreal rule is retired. References he gave (prime-time flat 2D cartoon
  comedy) are for the class of animation, not designs to copy.
- Third test started (Opus): flat 2D cartoon look, full puppet rigs (limbs, walk cycle, 7+
  mouth shapes, head turn), a two-character Episode 1 scene over real NASA video →
  `samples/e01/E01-toon-test-720p.mp4`, notes `production/TOON-FORMAT.md`.
- To do once a look is chosen: redraw the 17 locked masters in that look and re-lock them.
- **Test 2 result (photoreal talking face on CPU): not usable.** MuseTalk v1.5 ran, but took
  144 s of compute per second of video (2 threads, machine shared), 7.6 GB RAM; mouth barely
  moves, lower face blurred and no longer Jax; rest of picture frozen. Licence of its training
  data and two helper weights not settled, so review-only. 20 min of talk = ~48 h per episode.
  Only MuseTalk was tried. Record: `research/tooling/cpu-talking-face-benchmark.md`. This
  closes the photoreal in-house route; animation tests 1 and 3 still running.
- **Test 1 landed (painted look):** 70 s cold open, `samples/e01/E01-animation-test-720p.mp4`
  (11 MB). Cut-out Jax, Temi and PIP with lip-sync from our stems (Rhubarb, 9 mouth shapes
  painted in code), blinks, pose swaps; painted ship over NASA lunar video; Moon/Earth video in
  windows (~47 of 70 s NASA). 40.6–51.0 s is the photoreal cut-out comparison. 10 pictures, all
  via Antigravity. Render ~24 CPU-s per second of video (35 min ≈ 4.7 h on 3 workers).
  Showrunner checked: contact sheet, frames, mouth close-ups (mouth moves, but opens small),
  no frozen stretch except the title. NOT checked: sound, sync by ear. Weakness: motion-comic
  feel — heads tilt but do not turn, arms change by whole-pose swap, no walking. Sent to owner.
  Notes: `production/ANIMATION-FORMAT.md`. Test 3 (flat cartoon, full rigs) still running.
- **Test 3 landed (flat cartoon, full puppet rigs):** 56 s, E01 customs-desk scene (Jax and
  Mira) plus a 7 s ship landing, `samples/e01/E01-toon-test-720p.mp4` (11 MB); designs next to
  masters in `samples/e01/E01-toon-characters.jpg`. Heads from pictures (front + three-quarter,
  no features); eyes, brows, 9 mouth shapes, arms, hands, legs drawn and driven in code; walk
  cycle, head turn, reaction beat, stamp slam. NASA video in view all 56 s (new plate logged in
  `assets/toon-test-plates.json`). 7 pictures. Render 30.5 CPU-s per second (unoptimised).
  Showrunner checked: contact sheet, 2 full frames, design sheet, no frozen stretch. NOT
  checked: sound, playback. Showrunner's view from frames: bodies and hands are crude (tube
  limbs), likeness to the masters is weak, pale patch on the desk; the picture tool's own
  full-body designs look far better than the code-drawn bodies. Notes `production/TOON-FORMAT.md`.
- Picture tools: Codex limit message names plan "plus" (not Pro), daily window reset 14:52 UTC,
  working again after reset. Antigravity picture quota ran out ~15:30 UTC (reset in ~4 h 40 m).
- **Waiting on owner:** watch tests 1 and 3, pick the look/direction. Showrunner's proposal:
  combine them — test 1's richer art with test 3's jointed, moving bodies, rigs cut from
  picture-made full-body designs.
- **Owner (28 Nov, after tests 1 and 3):** combine them — test 1's art with test 3's moving,
  walking bodies and real locations — and make the next test. Codex is on a Plus plan (owner
  confirmed), with plenty of allowance: use it freely, more pictures if they smooth the motion.
  CLAUDE.md updated. Test 4 (combined) started with the test 3 builder.
- **Owner (28 Nov, later):** keep building the test; because the picture will sit below
  photoreal video, audio (voices, music, tunes, sound) and story/scenes must be raised hard.
  Study the best and most-shared scenes in cinema, TV and online video; take inspiration from
  how they work; fit into our larger story. Longer video or full episode decided after the test.
- Started in parallel (all Opus): (a) scene study → `research/story/scene-study.md`,
  `canon/SCENE-PLAYBOOK.md` (proposal), audits `episodes/E01|E02/playbook-audit.md`, incl. a
  recommendation on episode length for animation; (b) voice bake-off of expressive open
  voice models on CPU, licence-clean → listening reel `samples/voices/bakeoff-28nov/`, notes
  `research/tooling/voice-upgrade.md`; (c) music and sound upgrade (better instruments, main
  theme and motifs, real effects, mix) → reel `samples/audio/upgrade-28nov/`, notes
  `research/tooling/audio-upgrade.md`, sources `assets/audio-sources.json`.
  Test 4 (combined animation) still building. Only the owner can judge the audio reels.
- **Scene study landed (28 Nov):** `research/story/scene-study.md` (53 entries, each claim
  marked checked-by-search or from-memory), `canon/SCENE-PLAYBOOK.md` (PROPOSAL, 29 scene
  engines, set-piece rule: 3 signature scenes per episode with one cut as a 30–60 s short;
  opening and re-hook rules), audits `episodes/E01|E02/playbook-audit.md` (5 upgrades each;
  both scripts were staged for no-lip-sync photoreal — backs of heads, hidden mouths — and
  should be restaged now that puppets lip-sync). Showcase scene proposed: E01 scene 21 (the
  cannonball story on the rim). Showrunner skimmed the playbook (parts 1 start, 2–5), has not
  read the study or audits in full.
- **Owner decisions pending from it:** episode length (writer recommends 22–26 min in two
  halves; or keep ~35 and release in two parts; or test E01 whole); whether to reopen locked
  E01/E02 for the upgrades. Showrunner rulings pending: Lucía's ribbon to Seo in ep 10; a
  Seo–Mattias scene in Season 2.
- **Test 4 landed (combined):** 56 s, same customs-desk scene as test 3,
  `samples/e01/E01-toon-test4-720p.mp4` (11 MB), characters sheet
  `samples/e01/E01-toon4-characters.jpg`. Method: a library of PAINTED POSE pictures per
  character (test 1's look, made in Codex from the masters), switched pose-to-pose with a
  squash-and-settle pop, aligned at the neck; test 1's painted-mouth lip-sync (Rhubarb, opened
  wider), blinks, eye darts on every pose; 6-drawing walk cycle; counter as foreground layer;
  ship pinned to the ground after landing; Earthrise at 0.5x. 29 Codex pictures (Jax 17,
  Mira 9, ship 1, sets 2); Codex 5-hour window 18% used after. Render 21 CPU-s per second.
  Showrunner checked: contact sheet, 3 full frames, no frozen stretch ≥1 s. NOT checked:
  sound, playback at speed. Weaknesses: pose changes are hard cuts (arms jump, small details
  shift between poses), walk slides a little, faces small in the wide shot, much black window.
  Episode estimate: 150–250 pictures, ~12.5 CPU-hours render. Sent to owner.
- **Music and sound upgrade landed (28 Nov):** reel of 10 MP3s in
  `samples/audio/upgrade-28nov/` (+ORDER.txt): A/B of one E01 cue on new instruments (VCSL and
  FreePats CC0 samples, Voxengo recorded rooms), new 58 s main theme, 15 s title sting,
  Jax/Mira/PIP motifs, end-card tune, and the customs-desk scene before/after (new underscore
  timed to the gags, real footsteps/cloth/paper/stamp, voice chain, band ducking; music under
  78% of the scene, was 8%). New code: `music/v3mix.py`, `dsp.py`, `s1_themes.py`,
  `sfx/mix3.py`, opt-in band ducking in `edit/audio.py`. Sources logged in
  `assets/audio-sources.json`; notes `research/tooling/audio-upgrade.md`. Not found
  licence-clean: tabla, sitar, veena, bansuri, erhu, kora, oud. No licence-clean vocal-song
  route. Showrunner made `samples/e01/E01-toon-test4-newsound-720p.mp4` (test 4 picture + the
  remixed scene sound, same timing). NOBODY HAS LISTENED; measurements only. Sent to owner.

## 28 Nov (night IST) — owner's decisions after tests 4 and the audio reel
- **Length:** 22–26 min in two halves with a midpoint cliffhanger. **Locked E01/E02 reopened.**
  CLAUDE.md, season-01.md and the playbook header updated; playbook adopted as guidance.
- **Test 4 notes (owner):** Jax's walk is weird; Mira's lip is cut when the mouth opens and the
  teeth are misplaced; not smooth enough; look not great — make the leads more attractive and
  push the style further towards animation. More Codex pictures wherever they help.
- **Audio (owner):** new mix "sounds better"; compose more ourselves; get Indian and world
  instruments in even without a perfectly clean licence; improve effects with what we have.
  Showrunner's line: any free source whose terms do not forbid use in published music, plus
  in-house synthesis; no packs that explicitly forbid commercial use, nothing ripped from
  recordings (a claim could take a video down). Everything logged.
- **Next test = SAMPLE 5, 2:30–2:45:** customs desk (E01 sc. 3, complete) + the cannonball
  story on the rim (sc. 21, trimmed, clear helmets, ~20 s drawn cutaway), existing stems.
  Stage 1 running: animation builder — redesign sheet (2 style variants for Jax, Mira, Baron),
  drawn viseme mouths, proper walk, in-betweens, 10–15 s proof clip; music builder — world
  instruments, heart theme, cutaway cue, main theme B section, effects, reel 2.
- Also running: voice bake-off (reel pending); E01 script v4 rewrite to 22–26 min (Opus).
- **Voice bake-off landed (28 Nov):** reel in `samples/voices/bakeoff-28nov/` (3 MP3 parts,
  ORDER.txt, casting clips, numbers), notes `research/tooling/voice-upgrade.md`. Eight E01
  lines on Kokoro (current), Supertonic 3, Qwen3-TTS VoiceDesign, Chatterbox-Turbo (with a
  Kokoro reference and with a Qwen-designed reference) and Orpheus. Builder recommends
  Chatterbox-Turbo (MIT) for leads and acting lines, each character pinned to one ~10 s
  reference clip; Kokoro for bit parts; Qwen VoiceDesign (Apache-2.0) only to design casting
  clips (accents Kokoro lacks). Numbers: Chatterbox holds one voice (similarity 0.81–0.84),
  moves pitch 1.7–2.5x more than Kokoro, ~2–4 s compute per second of audio (episode pass
  ~1.2–2.4 h), no speed control (fast lines need time-stretch), no true whisper measured,
  name "Temi" misheard by every engine (needs respelling). Supertonic not usable (licence
  demands a machine-generated disclaimer); Orpheus licence not settled and slow. Chatterbox
  output carries an inaudible maker's watermark. NOBODY HAS LISTENED. Sent to owner.
- Disk: allowance was down to 6 GB free; deleted the closed talking-face benchmark, old
  render scraps of rejected formats and caches → 17 GB free.
- **Music stage 1 landed (28 Nov):** reel 2 in `samples/audio/upgrade2-28nov/` (8 MP3s +
  ORDER.txt). World instruments all SYNTHESISED in our own code (`music/worldsynth.py`: sitar,
  veena, tanpura, santoor, koto, kora, oud, bansuri, shehnai, duduk, erhu, sarangi, tabla with
  proper strokes and thekas, mridangam, dholak, djembe, talking drum) — no samples, so no
  licence question; whether they sound real is unchecked and is the main risk. New pieces
  (`music/s2_pieces.py`): Mira's motif on Indian instruments, a 34 s Indian piece, the Baron's
  heart theme (63 s), cannonball cutaway march (20 s), main theme with B section (76 s),
  customs sparring cue (28 s). Effects reworked (`sfx/fx3.py`): stamp, hull-felt landing, suit
  radio, low-gravity steps. `"mix_version": 3` in a shot list now turns on the new voice chain
  and band ducking; new shot lists should set it. Fixed a pitch-bend bug in `sfzr.py` (reel 1's
  Mira motif had two flat notes). NOBODY HAS LISTENED. Sent to owner. Music builder waits for
  the sample 5 timing to score it.
- **E01 script v4 written (28 Nov):** `episodes/E01/script-v4.md`, 3,066 words, 335 cues,
  ~25:01, 22 units, midpoint at 12:10 (the Baron picks up the pen; "Will Jax sell the Baron?").
  Restaged for animation, all five audit upgrades in, voice performance notes on lines, plants
  and E02 handover kept (checklist in `revision-notes-v4.md`). Showrunner ruled the ten open
  questions (`episodes/E01/showrunner-rulings-v4.md`); target after critic 23:30–24:15.
  Showrunner has NOT read v4 yet. Independent critic started (Opus).
- **Sample 5 stage 1 landed (28 Nov):** `samples/e01/E01-sample5-designs.jpg` (Jax, Mira, Baron:
  master | variant A | variant B), `E01-sample5-mouths.jpg` (drawn mouth shapes, blink, brows
  for Jax and Mira, pasted seamlessly), `E01-sample5-cutaway-look.jpg` (engraving style),
  proof clip `E01-sample5-proof-720p.mp4` (13 s). Showrunner approved variant B (pushed
  animated look) to build on; owner shown the sheet. Showrunner checked designs, mouth strip,
  proof contact sheet and a walk frame: mouths and designs good; WALK NOT SOLVED (legs ghost in
  dissolved in-betweens, feet slide ~7 px/frame); close-ups sit on black space; brow-up and a
  shout mouth missing. Face landmarks now automatic (MediaPipe). 40 Codex pictures; 5-hour
  window 35% used. Stage 2a (timeline + animatic, following script v4 staging with existing
  stems) started; music builder scores once the timeline is frozen.
- **E01 v4 critic review (28 Nov):** `episodes/E01/critic-review-v4.md` — READY AFTER FIXES
  (9 must-fix, 14 should-fix, 6 nice-to-have, 16 ranked cuts). Main points: runs long once
  acted (~25:35–25:50); logic/science slips (trunk/hat in sc. 19, "Shackleton floor", Sun
  "above" at the pole, drone delay should be 2.6 s); static scenes back to back (3→4, 13→14);
  Jax and Mira silent to each other 6:54–13:12; PIP's wrist unit used though E02 introduces
  it. Showrunner rulings sent to the reviser; v5 being written (target 23:30–24:15).
  Handover for E02 reviser: wrist unit introduced in E02 only; Chichikov faint again from E02.
- **Sample 5 stage 2a landed:** timeline FROZEN at 2:42.4 (`episodes/E01/sample5-shotlist.json`,
  40 shots, 44 lines: Part A customs desk 75 s incl. Noakes and the Baron's "I used to be
  taller!" button; 2 s card; Part B rim 85.4 s incl. 18.7 s cutaway and a 3.0 s silence).
  Animatic `samples/e01/E01-sample5-animatic-720p.mp4`. One new Kokoro line (Jax's laugh; may
  sound fake). Stage 2b (full picture build, up to 220 Codex pictures) and the score/mix are
  running in parallel; showrunner muxes the final mix onto the picture.
- **E01 script v5 LOCKED (28 Nov):** 2,819 words, 322 cues, 24:09 with pause allowance
  (Part One 11:44, Part Two 12:26). All 9 must-fix and 14 should-fix critic items applied.
  Showrunner read cold open, sc. 1–3, midpoint, tag, closing note; rest relies on the critic.
  E02 handover list (12 items) in `episodes/E01/revision-notes-v4.md` (v5 section).
  E02 rewrite to the new format started (Opus). E03–E10 retargeting waits for the owner's
  verdict on sample 5.
- **Sample 5 score and mix landed:** `samples/audio/sample5/sample5-mix.mp3` (2:42, 2.6 MB) plus
  music-only and effects-only stems; cue sheet `episodes/E01/sample5-cue-sheet.md`; WAV master
  in scratchpad audio2/out3/ (162.441 s). −16.0 LUFS, −2.2 dBTP, every line ≥10.5 dB clear in
  the speech band. Part A: motifs sparring, dead stops before the stamp; Part B: vacuum (suit
  breathing only), heart theme on duduk, cutaway march with stall and swap, 3 s near-silence,
  unresolved ending. NOBODY HAS LISTENED. Mix mp3 sent to owner ahead of the picture.
- **E02 script v4 written (28 Nov):** `episodes/E02/script-v4.md`, 2,741 words, 320 cues, 24:08
  (Part One 12:27, Part Two 11:40), 20 units. Midpoint: Kaguya stops Jax wearing the robe —
  "You've worn one before." Signature scenes: the branch (comic, SHORT, Jax's lie drawn and
  erased by Lucía's invoice), the robe (heart), the sunset run (action, new). Showrunner ruled
  the 11 open questions (`episodes/E02/showrunner-rulings-v4.md`). Not read by showrunner yet.
  Independent critic started. Note for E03: Seo's mother must be dead / contact is an aunt.
- **SAMPLE 5 landed (28 Nov):** `samples/e01/E01-sample5-720p.mp4` (2:42, 26 MB, with the
  composer's final mix; −16.2 LUFS, −1.4 dBTP after AAC), sheet, 10 frames, characters sheet.
  Part A customs desk (walk on twos + knee-up tracking, two-shots and close-ups with drawn
  lip-sync, stamp, Noakes, the Baron's button); card; Part B the rim (clear helmets, real
  Earth plate, 19 s engraving cutaway with the mid-air swap, 3 s silence on the plate). 147
  Codex pictures in total (5-hour window 89% used at the end; weekly 24%). Render 13 CPU-s
  per second (12.5 min for 2:42). Showrunner checked: contact sheet, 3 full frames, loudness,
  one 1.25 s frozen stretch at 0:54. NOT checked: sound, playback at speed, every pose change.
  Showrunner's notes: designs and cutaway strong; Mira's mouth opens too wide for a dry line
  (reads as shouting); close-ups and all of Part B still sit on mostly black sky; walk short
  and stiff; gestures pop; Jax's body acting hidden by close-ups. SVS 4944 plate still blocked
  from this machine. Sent to owner. **Waiting on owner:** verdict on sample 5; voice engine
  choice; then longer video or full episode.
- **E02 v4 critic review (28 Nov):** `episodes/E02/critic-review-v4.md` — READY AFTER FIXES
  (9 must-fix, 13 should-fix, 11 nice-to-have, 17 cuts). Runs ~24:36 as acted; a quiet
  repetitive stretch 16:17–20:22; siege rules unclear (why wait for sunset; AIR numbers; tag's
  far side). Midpoint line and escape physics pass their checks. Rulings appended to
  `episodes/E02/showrunner-rulings-v4.md`; v5 being written. Bible's visual direction rewritten
  for the animated format. Continuity pass to reconcile: Lucía knows Seo cut her fuel line
  (E02) vs suspicion on Idris (E06). E03 still has Seo's mother alive (3 places).
- **E02 script v5 LOCKED (28 Nov):** 2,632 words, 320 cues, 23:54 (Part One 12:05, Part Two
  11:49). All 9 must-fix, 12 of 13 should-fix, 17 cuts applied. Showrunner read cold open,
  midpoint, tag; rest relies on the critic. Canon notes added to season-01.md. Production
  to-dos: Keeping House set redrawn without red pillars; Arakawa mouth set. E03 handover
  (17 items) in `episodes/E02/revision-notes-v4.md` v5 section.
- **Scripts now:** E01 v5 and E02 v5 locked (animated, ~24 min). E03–E09 are old-format
  drafts awaiting retargeting; E10 not written. Retargeting waits for the owner's verdict on
  sample 5.

## 29 Nov — owner's verdict on sample 5; sample 6 started
- Owner: sample 5 "still needs smoothness; very abrupt at places"; the Baron's voice sounds
  young (should sound like an old sailor); Mira's voice is heavy (soften). More Codex pictures
  wherever they smooth the motion. He wants another, better-refined 2-minute sample; only then
  longer videos.
- **Sample 6 (~2:10):** customs desk (locked v5 sc. 3) + the rim (v5 sc. 13 trimmed, the tale
  drawn across the sky). Running: voice builder — recast Baron (old, weathered) and Mira
  (softer, lighter), render every line of both scenes, casting reel
  `samples/voices/recast-29nov/`, stems in scratchpad s6/dialogue/; animation builder stage A —
  abruptness log of sample 5, layered arm/head rigs, drawn in-betweens, mouth size tied to
  loudness, eased camera, brighter frames, before/after proof
  `samples/e01/E01-sample6-proof-720p.mp4`. Then: timeline → score/mix (lighter chain on Mira)
  ‖ full build → independent frame-level QA → fixes → owner.
- E03–E10 script work and the cast/set redraw stay parked until sample 6 is judged.
- **Sample 6 stage A landed (29 Nov):** abruptness log of sample 5
  (`samples/e01/sample5-abruptness-log.md`: 36 hard cuts, 27 one-frame pose swaps, 752
  one-frame mouth swaps ignoring loudness, plate stutter in Part B, frozen 0:54). Toolkit
  (`production/tools/toon/s6_smooth.py`): picture-made arm rigs (upper arm, forearm, 8 hands)
  for Jax, Mira, Baron with eased arcs; mouths held ≥2 frames and sized to loudness; eased
  brows/blinks; head moves from speech stress; blended plate frames; eased push-ins; the tale
  drawn across the sky; laugh on drawn in-betweens. Proof
  `samples/e01/E01-sample6-proof-720p.mp4` (27.7 s, before/after of two passages). Showrunner
  checked a contact sheet and a 12 fps strip of one gesture: arm sweeps continuously, Mira's
  quiet line uses small mouths; one blink frame shows blank white eyes (warp artefact — needs
  a drawn half-closed eye). Not built yet: arm-less bodies for Mira, Noakes, Baron, suited Jax;
  in-betweens for big pose changes; drawn cutaway transitions. Only 9 pictures used so far
  (5-hour window 5%, weekly 25%). Proof sent to owner. Waiting for the recast voice stems to
  start the timeline.
- **Owner on the stage A proof (29 Nov):** "still a lot of issues. Hands are different. Mouth
  needs the most work, eyes, lips etc." Showrunner looked at full-size frames and agrees:
  rig hands do not match the characters (size, style, skin tone); mouth shapes made as
  separate edits have different lips and read as expressions, not speech (a pursed kiss with
  shut eyes on a dry line); eye states differ; blink mid-word. Lesson for the showrunner's
  checks: judge faces and hands on full-size frames, not contact sheets, and get an
  independent critic's eyes on frames before the owner sees a sample.
- **Stage A2 started:** one-sheet mouth charts (9 speech shapes, same lips/teeth) and one-sheet
  eye sets per character and angle; expression held per line, blinks between phrases; hands
  drawn as part of the character's pose with 3–5 drawn in-betweens (no generic hand sprites).
  Deliverable: 20–30 s face-and-hands test `samples/e01/E01-sample6-facetest-720p.mp4`, face
  sheets, 12 full-size frames. The 2-minute build waits for this test to pass.
- **Stage A2 face test landed (29 Nov):** `samples/e01/E01-sample6-facetest-720p.mp4` (20 s,
  old stems), face sheets, 12 frames. One 3×3 mouth chart and one 3×4 eye chart per character,
  registered on the head; expression held per line; blinks between phrases; gestures as whole
  drawings with 3 drawn in-betweens (no generic hands). 22 pictures. Showrunner checked three
  full-size frames and a 12 fps strip of Mira: lips now consistent, Mira's hand belongs to
  her; a visible seam line on Jax's cheek beside the mouth; builder reports the Baron's bare
  hand where a glove should be, enlarged "wide" eyes on Jax and the Baron, a darker lip on
  Mira's widest shape, mild boil between in-betweens. NOT sent to the owner yet: an
  independent frame-level QA critic (Opus) is reviewing it first; fixes follow.
- **Voice recast landed (29 Nov):** reel `samples/voices/recast-29nov/` (2 MP3 parts + ORDER).
  Baron → designed voice D3 (very old, low, husky; 86 Hz vs 110 Hz before; roughest of five),
  runners-up D5, D1. Mira → designed voice D2 (warm, bright, light, Indian English; 11% energy
  below 250 Hz vs 17% before), runners-up D5 and Kokoro bf_emma; D2 is the least stable
  (similarity 0.72–0.86). Both cloned per line with Chatterbox-Turbo from a pinned reference
  (`production/voices/*.flac`, `voices.json`). Jax and Noakes stay on Kokoro; Jax's laugh is
  a Chatterbox take. All lines of v5 scenes 3 and 13 rendered: scratchpad s6/dialogue/ (42
  stems, manifest). Scene 3 = 41 s end to end; scene 13 = 76.5 s with the Baron +8% (needs
  trims to reach ~70 s). NOBODY HAS LISTENED. Reel sent to owner.
- **Face test QA (29 Nov):** `samples/e01/E01-sample6-facetest-QA.md` — NOT ready for the
  owner: 3 blockers (seam and redrawn moustache/nose on Jax's wide mouths; Mira's floating
  tapping hand; smudged brow on Jax's wide eyes), 10 noticeable (eyes change design or snap,
  the Baron's finger frozen 4.4 s, gestures too few drawings, a cut on closed eyes), 8 minor.
  Fixed versus the earlier proof: kiss mouths gone, Mira's lips consistent, no generic hands,
  closures land. Builder is fixing against the table and rebuilding the test on the recast
  stems; the critic re-checks before the owner sees it. Ruling: the Baron's suit gloves are
  pale grey-white with a gold cuff (to lock in CHARACTER-LOCKS when the redrawn cast is locked).
- **Face test pass 2 landed (29 Nov):** rebuilt on the recast stems (21.5 s). Builder reports
  all 3 blockers fixed (moustache/nose/chin always from the base drawing; full drawn arms;
  crisp brows), gaze changes through halfway drawings, gestures with more drawings, the
  Baron's grey gloves; still open: no F/V shape, the Baron's half-blink reads as a wink at
  17.3 s, his mouth barely shows under the moustache, slightly darker skin under Jax's widest
  mouth, mild boil between gesture drawings. Showrunner looked at two full-size frames (Jax
  talking: clean, no seam; the Baron's gloved hand: matches). Critic's re-check running.
- **Face test re-check, pass 2 (29 Nov):** NOT READY, 1 new blocker: the Baron's finger drops
  ~230 px for 3 frames and pops back; his hand pops in/out; his mouth barely shows under the
  moustache; dark spill at his lip. Confirmed fixed: Jax's mouth seam, moustache, chin tuft,
  brows; Mira's glance and blink timing; subtitles clear of hands. Still open: Mira's paper
  rises with no hand for 4 frames and her tapping hand pops; Jax's second plea pose jumps;
  no F/V mouth. Shots 3 and 4 pass. Builder on a third, targeted pass (the Baron's gesture
  rebuilt, moustache as lip-sync, Mira's and Jax's hands, F/V shape); then to the owner with
  named caveats.
- **Face test pass 3 (29 Nov) — sent to owner:** the Baron's gesture rebuilt (arm rises from his
  side, small wag, no jumps; grey glove), his moustache takes part in the lip-sync, symmetric
  blink; Mira's form held by her hand from the first frame, tapping arm with sleeve in and out
  over 4 drawings; Jax's second plea with in-betweens; F/V mouth added; Jax's stubble kept.
  13 pictures (5-hour 29%, weekly 29%). Showrunner checked 6 fps strips of shots 1 and 5 and
  two full-size frames: hands match the characters, no pop seen at that sampling. No third
  critic pass. Caveats named to the owner: arms swing in from the frame edge; Mira's paper
  sweeps a wide arc; the Baron's far eye closes slightly early; sleeves shift a little between
  gesture drawings; one larger step in Jax's second plea (~f191). Nobody has listened.
  **Waiting on owner:** verdict on the face test and on the recast voices; then the 2-minute
  build.
- **Owner on face test pass 3 (29 Nov):** Mira's face still moves sideways — "the top half is
  moving different and the bottom half is shifting"; Jax better but can improve. **The Baron
  (D3) and Mira (D2) voices are approved** ("voices are fine for now"). One last try at the
  face sample in the current style; if faces still fail, change strategy. He asks whether to
  switch to simpler artwork (simpler faces, classic action-cartoon simplicity) and wants a
  suggestion.
- **Running:** (1) painted-style last try — talking face built in a head-locked canvas, jaw as
  a vertical-only warp of the base drawing, only the mouth itself from the chart with frozen
  anchors, measured to ±1 px, plus a stabilised side-by-side clip; (2) FALLBACK in parallel
  (new Opus builder, `production/tools/toon_simple/`): the same 21 s test in a simpler flat
  style of our own (bold outline, flat colour, features as separate clean shapes) →
  `samples/e01/E01-sample6-facetest-simple-720p.mp4`, designs sheet, `production/TOON-SIMPLE.md`.
  Both go to the owner together so he can choose. Showrunner's suggestion to the owner: yes,
  simpler faces are the right fallback — our own designs, not any existing character or show.
- **Face test pass 4 (painted style, last try) landed:** cause found — each mouth drawing was a
  whole lower-face patch aligned on its own (Mira's cells up to 21.7 px apart sideways, and
  ~10 px off her real lips). Now: mouth cells aligned once and frozen; only lips/teeth/tongue
  from the chart; jaw, chin, cheeks, stubble are the base drawing moved straight down, eased.
  Builder's numbers: Mira's lip midpoint within ±1.3 px ("aunt") and ±0.9 px ("blank") of the
  nose line; Jax not measurable, "solid by eye". Stabilised side-by-side clip delivered.
  Showrunner looked at a head-locked 12 fps strip of Jax: holds; one odd blocky-teeth frame.
  Critic's stability check running. Simple-style fallback still building.
- **Critic's stability check (pass 4):** sideways slide of the lower face is FIXED by the
  critic's own measurement (chin within ~±1 px of the nose for Mira and Jax; rides with the
  head). NOT READY for one blocker: a hard-edged lighter rectangle beside Jax's mouth on open
  shapes. Likely cause of the owner's "top half moving different": Mira's brows jump up to
  ±7 px during blinks. Also: Mira's rest mouth is a different drawing ~5 px off her talking
  shapes (8 visible steps); Jax's lower lip vanishes on some frames; one block-teeth shape.
  Builder on a final targeted pass; then to the owner together with the simple-style test.
- **Simple-style fallback landed (29 Nov):** `samples/e01/E01-sample6-facetest-simple-720p.mp4`
  (21.5 s, same lines and stems), designs sheet `E01-sample6-simple-designs.jpg`, 12 frames,
  `production/TOON-SIMPLE.md`, code `production/tools/toon_simple/`. Flat bold-outline style of
  our own; one blank head per character with mouths (10 shapes), eyes, lids and brows drawn in
  code at fixed anchors; jaw vertical-only; gestures as whole flat drawings. Builder's
  measurement: mouth and chin within ±1 px of the nose on all 516 frames. 34 pictures; render
  2.7 min. Showrunner looked at the designs sheet and two full-size frames: faces are solid and
  clean, hands match; but the look is plainer — Mira's code-drawn eyes are small and she loses
  glamour; windows mostly black. Not yet through the critic. Held to send with painted pass 5.
- **Painted face test pass 5 landed:** Jax's box beside the mouth gone (patch cut by colour,
  soft edge, inside the face outline); Mira's brows always from the base drawing (0 px change
  through blinks); her rest mouth from the same aligned chart (0.0 px rest-to-talk step);
  Jax's lower lip and square teeth fixed. Showrunner checked enlarged 12 fps strips of Mira
  (1.2–3.2 s) and Jax's close-up: both faces hold together. Seen and sent back for a quick
  fix: Mira's closed eyelid is a skin-coloured blob for a frame or two in blinks; a small dark
  dash outside her mouth corner on a few shapes; a lighter patch on one Jax mouth shape.
  Then both tests (painted and simple) go to the owner.
- **Painted face test, final version, and simple-style test SENT TO OWNER (29 Nov).** Painted:
  Mira's closed lid drawn properly, dash at her mouth corner removed, Jax's patchy F/V shape
  dropped to his rest mouth. Showrunner checked every frame of Mira's first blink and of her
  open-mouth passage at full size: face holds; the closed frame's far eye shows a slightly odd
  dotted lash ring for one frame. The critic has not seen this last painted pass or the simple
  version. Nobody has listened. **Waiting on owner:** choose painted or simple (or simple made
  more attractive); then the 2-minute build.

## 29 Nov (later) — owner: painted style improved, not final; simple style rejected
- Owner: painted face test "definitely improved… much better… still not final; still lack in
  smoothness". Simple style rejected ("back in the 90s or 2000s"). One more painted sample
  focused on finesse and smoothness; then he decides whether to proceed with the project or
  hold it, and whether to go to a 2–2.5 minute video. He also asked for the capacity maths.
- **Capacity estimate written:** `production/CAPACITY.md`. Pictures are the tightest limit
  (Codex Plus: ~200 per 5-hour window, ~1,000 a week, from the usage log) → about 1.5–2
  episodes a week; agent posing hours second (40–60 per episode, estimate); the machine is not
  the limit. Realistic today: ~2 episodes a week with 3–4 shorts each; not one a day.
- **Sample 7 started (finesse):** one continuous ~35–40 s piece of the customs desk scene on
  the approved voices: mouths on ones with in-betweens, whole-body life (breathing, shoulders,
  hair, braid, earrings), gestures on ones with drawn in-betweens plus interpolation, eased
  eyes and brows, camera life and cuts on movement, motion blur. Up to 250 Codex pictures.
  Then: mix by the music builder, independent frame-level QA, fixes, owner.
- **Sample 7 first pass (not sent to owner):** 35 s continuous scene built in ~25 minutes with
  3 pictures; only part of the finesse brief done (one blended mouth in-between per change —
  some smudgy; body follows the head and breathes; eased push-ins; blur on the walk and one
  arm). Not built: gestures on ones (still on twos, spikes at Mira's tap and Jax's plea), hair
  and collar secondary motion, eased saccades, cuts on movement, a visible walk. Builder's own
  checks incomplete. Sent back with no time box: rigid arm pieces cut from the character's own
  drawings animated on every frame, secondary motion regions, clean mouth in-betweens,
  listener acting, proper walk-up, blur on all fast moves, full frame-level self-check.
- **Sample 7 second pass (not sent to owner):** 37.5 s, 10 shots. Built: arms as rigid pieces
  moving on every frame (no doubled hands; Mira's tap spikes gone), three-layer bodies (body,
  hair, face) with lag, earrings, 6-frame blinks, knee-up walk, blur on everything. Still
  short: mouths on twos (no true half-way shapes), Jax's hands enter and leave too fast
  (frames 547–548, 634–638), Mira idle in the wide shot, straight far arm in the walk, no
  action carried across cuts, builder's own checks incomplete. Showrunner looked at ten
  full-size frames and three strips (walk, hand entry): no broken hands or faces seen; not
  every frame checked. Timing now LOCKED. Three jobs running in parallel: builder pass 3
  (remaining items), independent frame-level QA of pass 2 (`samples/e01/E01-sample7-QA.md`),
  score and mix to the shot list (`episodes/E01/sample7-cue-sheet.md`).
- **Capacity revised** (`production/CAPACITY.md`): at this finish level render is 155
  CPU-seconds per second (17 h per full episode pass unless reduced) and posing 3–4 agent-hours
  per minute; honest figure is about one episode a week, not two. Owner not yet told.
- **Sample 7 pass 2, independent QA: NOT READY** (`samples/e01/E01-sample7-QA.md`). Three
  blockers, all blends between drawings: Mira's and Jax's blinks and gaze changes are
  cross-fades (ghost double eyes), mouth changes are blended (ghost lips). Showrunner confirmed
  the Mira blink crop. Probable cause: blur sub-frames averaged across drawing switches plus
  opacity ramps. Also: skin patch beside Jax's wide mouth, walk arm loose at the shoulder,
  paper floating in the wide shot, hands arriving as smears. Measured fine: jaw and brows no
  longer slide. All findings sent to the builder for pass 3.
- **Sample 7 mix done** (`episodes/E01/sample7-cue-sheet.md`): −16.1 LUFS, −2.2 dBTP, 37.5 s,
  cut to pass 2's picture. Nobody has listened. Effect times must be re-synced to pass 3.
- **Sample 7 pass 3 (not sent to owner):** blends fixed (one drawing per layer per frame),
  in-between mouth charts on ones, stamp and page turn in the wide shot, elbowed walk arms,
  slower hands, lag layers, adaptive blur (62.8 CPU-s per second). 9 pictures in total. Sound
  re-synced to it (−16.1 LUFS, −2.2 dBTP; nobody has listened). **Independent re-check: NOT
  READY, close.** Blockers: Jax's half-lid eye cell shows two irises (f704–729, f424–434,
  f527–531); torn leftovers behind the walk arm (f99–104, f124–133). Should fix: paper patch
  on Mira's fingertip, one-frame jolts at f321 and f643, stamp hit not visible. Sent to the
  builder as pass 4; then a final re-check, mux, owner.
- **Sample 7 pass 4 SENT TO OWNER (29 Nov, ~11:40 UTC):** `samples/e01/E01-sample7-720p.mp4`,
  37.5 s, 10 shots, with the score and mix (−16.1 LUFS, −2.1 dB peak). Independent final
  check: READY WITH NAMED CAVEATS, no blockers (`samples/e01/E01-sample7-QA.md`). Caveats:
  nobody has listened (sound and lip-sync unchecked by ear); Jax's back near-still on his line
  in the over-shoulder shot; stamp small in the wide shot; mouths step between drawn shapes;
  last shot's almost-smile is in the eyes only. Showrunner checked full-size strips of Jax's
  eyes, the stamp, the walk and Mira's blink; not every frame. Cost: 9 pictures, four builder
  passes of about 3 h 15 min in all, three independent checks, render 64 CPU-s per second.
  **Waiting on owner:** proceed or hold; if proceed, the 2–2.5 minute video.

## 29 Nov (evening IST) — PROJECT PAUSED by the owner
- Owner after sample 7: "this is not working correctly for now, and we will need to pause this
  project for now." May resume in 15 days to a month. He asked for everything to be saved to
  Google Drive with a summary and the technical setup, so a new session can pick it up.
- Drive folder renamed to **Universe Undelivered Series for YouTube** (same id).
- Owner (later the same evening): 10 MB parts on Drive are not good enough; if everything is in
  the GitHub repo, a Drive copy is not needed. **So GitHub holds everything:** the files that
  lived only on the cloud machine go into `archive/pause-2026-11-29/` in the repo. This
  replaces the old rule "large media never goes in git" for the pause archive only. Drive gets
  only the handover document and the final sample, in `00-START-HERE (project paused 29 Nov
  2026)` (id `1DRSHs0Yd9Vs8BHPaCVP11MafsWCEWRi4`). rclone was not used: it needs the owner's
  Google sign-in saved in the environment settings and a new session.
- Written: `PAUSE-HANDOVER.md` (summary, timeline, technical setup, where things are, how to
  resume), `production/ENVIRONMENT.md` (software to reinstall).
- All production work stopped. No agents left running after the upload finishes.
- **Pause archive DONE (29 Nov, ~16:10 UTC).** In the repo and pushed (head `5991882` plus this
  note): `archive/pause-2026-11-29/` with 2,114 files, about 997 MB: `working-assets/` (644 MB:
  every file the sample 7 renderers and sound scripts were traced reading, unchanged; face
  charts, rigs, stems; all other tool-made pictures as WebP), `masters-1080p/` (305 MB; sample
  5 master in three parts), `README-RESTORE.md`, `MANIFEST.tsv`. `.gitignore` now lets audio
  files through under `archive/`. Software list: `production/ENVIRONMENT.md`, `production/env/`.
  Left out on purpose: models, Python environments, most instrument libraries, raw NASA and
  old-film downloads, old renders, and 237 picture-tool run logs that matched the credential
  check. NOT verified: a real re-render from the restored files on a fresh machine.
- Drive: handover uploaded as a Google Doc in `00-START-HERE (project paused 29 Nov 2026)`
  (doc id `1_gsdXRZHbs2E4jrCvsbYW9ArHuiriCdd2a8hQZwvhx0`). The final sample video (8.9 MB) was
  refused by the Drive connection (about 3 MB per call from this session); it is in the repo
  and was sent to the owner in chat.
- Known small bug for whoever resumes: `python3 production/tools/toon/s6_face2.py mid` fails
  (`build_mid` is defined after the main block); import the file and call `build_mid()`.
- Owner (29 Nov, after the archive): no Drive copy needed, GitHub is enough. Nothing further
  to do for the pause. Project is parked until the owner restarts it.
