# E01 sample 7 (37.5 s): cue sheet and mix measurements (pass 3 picture, 29 Nov)

Score, effects and final mix for `episodes/E01/sample7-shotlist.json` (timing locked), re-synced to the
pass 3 picture. Nobody has listened to it. The agent that made it cannot hear, so every number here is a
measurement.

**Files** (scratchpad `s7/`)
- **Master:** `sample7-mix.wav`. 48 kHz, 24-bit stereo, 1,800,000 samples = exactly 37.5 s, from
  picture zero. Not muxed onto the video.
- **Stems** (same gain as the mix): `snd/sample7-stem-music.wav`, `snd/sample7-stem-effects.wav`,
  `snd/sample7-stem-dialogue.wav`.
- **Score render:** `snd/cue_s7.wav`.
- **Report:** `snd/sample7-report.json` (it also records every effect time used).

**Re-render** (about 30 s total):
1. Score: `python3 production/tools/music/sample7_score.py SCRATCH/s7/snd/cue_s7.wav`
2. Mix: `python3 production/tools/sfx/sample7_mix.py SCRATCH/s7/snd/cue_s7.wav SCRATCH/s7/snd [--fx-times new.json]`

Effect times are the named entries in `FX_TIMES` at the top of `sample7_mix.py`. A JSON with only the
changed entries overrides them. Effects are on their own stem.

## Score (`production/tools/music/sample7_score.py`; all ours)
Themes: JAX = his D-Dorian swing head; MIRA = her Sa-Re-Ga-Pa-Dha cell on F and the santoor "clock".
Moved for pass 3: only the opening santoor notes and the two tap notes. Everything else is unchanged.

| In | Out | What plays | Theme | Entry / exit |
|---|---|---|---|---|
| 0.0 | 3.6 | tanpura drone on F, swelling in over 1.6 s; santoor notes at **0.12 and 0.30** (before the stamp lifts at 0.42); air for the stamp, the page and "Next."; one santoor note on her **head turn (2.90)** | MIRA | drone in from about −48 dBFS, out 2.4–3.6 |
| 3.55 | 10.5 | Jax's colour on his walk: swung nylon guitar, pizz on his footfalls (softer as he slows), clarinet head 3.6–5.9, a small slowing echo at 9.95 | JAX | clarinet swells in over 0.8 s; this section is mixed 2 dB down |
| 10.9 | ~12.5 | the stop: soft D-major guitar chord + one vibes note, left to ring | JAX | natural ring-out |
| 12.5 | 17.4 | **no music** | | |
| 17.45 | 18.4 | bansuri "hm", two notes with a slide | MIRA | |
| **20.38, 20.80** | — | two very soft santoor notes on her two taps (none on the first soft touch at 20.0) | MIRA | |
| 22.2 | 27.3 | under the plea: guitar + pizz very low, clarinet head low, vibes sparkle at 25.45, soft chord at 26.35 | JAX | clarinet in 22.3–23.0, out 25.6–27.2 |
| 27.3 | 29.25 | **no music** | | |
| 29.25 | 31.3 | one sly low bassoon under his lean | | swells in, out by 31.3 |
| 32.2 | 37.5 | THE BUTTON on the almost-smile: bansuri G–A–C with a slide into C, santoor run, harp, warm F(add9) on violas, tanpura; rings into the fade | MIRA | all swell in; out by 37.4; button 3 dB down |

**Fixed this pass: swells on the synthesised instruments now work.** The tanpura, santoor and bansuri
(`worldsynth.py`) ignored expression and volume controller data, so `Cue.swell()` did nothing on them.
The previous render's tanpura started at full level at 0.0 s.

**Also fixed: controller timing.** All instruments now hold each controller value until the next event,
as MIDI does (`sfzr.cc_curve`). Before, the level was interpolated from the track's first value to the
first swell, which affected notes that came before a late swell. This also changes any older cue that had
notes before its first swell, slightly.

**Instruments:**
- VPO 3 (clarinet, pizz, bassoon, violas), VCSL (vibes, concert harp), FreePats guitar.
- Our synthesised tanpura, santoor and bansuri.
- Room: Voxengo Scala Milan Opera Hall IR.

## Effects (`production/tools/sfx/sample7_mix.py`, own stem)
Times are from the coordinator's pass 3 renderer keyframes and frame checks. I re-checked the stamp myself.

| Time (s) | Effect | Source |
|---|---|---|
| 0–37.5 | hall room tone: 2 real beds + our hall tone + fluorescent hum, high-passed; in 0.6 s, out 1.5 s | CC0 Freesound (qreiff, Sheyvan, kyles) + ours |
| **0.583** | the routine stamp (real rubber stamp, our thunk, real desk bang, ink tack; high-passed, slightly right and back) | CC0 + ours (`fx3.stamp`) |
| **1.45** | page turn | CC0 paper rustling (12beesinatrenchcoat) |
| **2.2** | soft paper settle as the page lowers | ours (paper slip) |
| **1.45, 2.90** | Mira cloth: looks up, head turn | CC0 cloth (Kodack) |
| 3.40–5.62 | 5 steps (walk pass, closer); cloth before each; our strap tick every 2nd step | CC0 shoe steps (kyles) + ours |
| 6.00–10.44 | 9 steps (tracking), softer into the stop; strap ticks | same |
| 10.90 | the stop: soft scuff + cloth | CC0 |
| 13.15, 16.45 | Jax cloth: pitch, retort | CC0 cloth |
| **18.1, 18.15** | Mira cloth and form-lift rustle as the form visibly rises | CC0 cloth + ours |
| **19.0** | form settles | ours (paper card tap) |
| **20.0** | first finger touch, soft (−24 rel.) | CC0 desk bang, high-passed |
| **20.38, 20.80** | the two taps | same |
| **21.1–21.85** | Mira lowers the form: paper (faded in) + cloth, soft | CC0 paper rustling + cloth |
| **22.0–23.2** | plea up: one cloth movement stretched over the 1.2 s move | CC0 "Clothes movements (walking foley)" (xkeril) |
| 22.15 | shoulder dip | CC0 cloth |
| **24.9–25.5** | the emphatic beat (stretched cloth, louder) | xkeril |
| **26.05–27.0** | hands down (stretched cloth) | xkeril |
| **29.15–29.6** | the lean (stretched cloth), counter creak at 29.45 | xkeril + CC0 chair creak (kennydoug) |

The early off-screen form movement at 15.75 has no sound on purpose. It is barely visible, and it falls
under "You don't have an aunt."

**Stamp frame check.** I tracked the stamp/paper in the wide shot and the frame-to-frame motion of the
desk and lamp:
- the stamp appears at frame 10 (0.417 s) and comes down by frame 12 (0.500);
- it holds still at frames 12–14 (desk motion 10.6 → 5.0 → 5.6);
- the shake starts at frame 15 (0.625: motion jumps to 31.3 and stays about 29 for two frames).

I put the impact on **frame 14 (0.583 s)**, one frame before the visible shake. The measured transient in
the effects stem starts at 0.588.

**Effects stem onsets, measured:**

| Effect | Onset (s) |
|---|---|
| stamp | 0.588 |
| stop | 10.911 |
| taps | 20.389, 20.809 |
| santoor on the head turn | 2.900 |
| santoor tap notes | 20.379, 20.796 |

**No new licence questions.** The xkeril cloth take was already fetched and logged; it is now marked as
used in `assets/audio-sources.json`.

## Dialogue (unchanged)
- **Stems:** as named in the shot list. Cross-correlation with the guide audio: 0.0 ms offset.
- **Mira, lighter chain:** high-pass 80 Hz, no low-mid cut, +1.2 dB at 3.2 kHz, 2:1, light de-ess at 6.5 kHz.
  No preset was recorded for the "lighter chain"; this is my reading of it.
- **Jax, the v3 chain:** high-pass 95 Hz, −2.5 dB at 220 Hz, +2.5 dB at 3.2 kHz, +1.5 dB air, 3:1, de-ess at 5.5 kHz.
- **Level and room:** lines at −23 LUFS before the master. Masonic Lodge hall at −21 dB, high-passed at 300 Hz.
- **Placement:** wide: Mira +0.2. Over-the-shoulder: Mira +0.15, Jax −0.25. Close-ups and the walk: centre.
- **Ducking:** speech-band ducking with a 0.6 s release.
- **Clarity fix:** lines under 12 dB had the music eased down around them: "Next." 5.0 dB, the plea line 6.4 dB.

## Measured (master WAV)

| Measure | Value |
|---|---|
| Integrated loudness | **−16.08 LUFS** |
| True peak | **−2.2 dBTP** |
| Stems | music −22.6, effects −33.5, dialogue −15.1 LUFS |
| First / last 10 ms | −64.2 / −72.6 dBFS |
| Length | 1,800,000 samples |

**Speech-band (1–4 kHz) clarity per line, dB:**

| Line | Text | dB |
|---|---|---|
| L01 | Next. | 12.2 |
| L02 | There's no one else here. | 21.2 |
| L03 | It's procedure. Next. | 17.6 |
| L04 | Parcel, one… | 15.6 |
| L05 | Here's my situation… | 26.6 |
| L06 | You don't have an aunt. | 30.3 |
| L07 | You don't know that. | 24.5 |
| L08 | Your form says next of kin: none. | 13.8 |
| L09 | She's very distant… Section twelve. | 12.3 |
| L10 | There are nine sections. | 27.0 |
| L11 | Which is why twelve is so exclusive. | 16.5 |

"Next." sits right after the page turn (1.45) and over the page lowering (to 2.3). The page and settle
sounds are kept soft for that reason.

**Music level by passage** (music stem, 0.25 s windows, dBFS RMS, loudest / quietest):

| Passage | Loudest | Quietest |
|---|---|---|
| 0–3.4 | −24.6 | −34.1 |
| walk 3.4–6.2 | −18.8 | −26.1 |
| 12.5–17.4 | −39.3 | −91.8 |
| plea 22.2–27.2 | −29.7 | −41.9 |
| 27.3–29.2 | −41.7 | −67.1 |
| button 32.3–37.5 | −20.9 | −74.6 |

## Listen for
- Does the stamp land on the desk shake?
- Do the taps sit on the finger, not the lift?
- Does the stretched cloth follow Jax's slower plea, or smear?
- Do the openings and exits feel eased? The tanpura now really fades in.
- Is "Next." clear through the page sound?
- Is the button small enough?
