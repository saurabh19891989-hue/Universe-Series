# E01 sample 7 (37.5 s): cue sheet and mix measurements

Score, effects and final mix for `episodes/E01/sample7-shotlist.json` (timing locked). Nobody has
listened to it. The agent that made it cannot hear, so every number here is a measurement.

**Files** (scratchpad `s7/`)
- **Master:** `sample7-mix.wav`. 48 kHz, 24-bit stereo, 1,800,000 samples = exactly 37.5 s, from
  picture zero. Not muxed onto the video.
- **Stems** (same gain as the mix): `snd/sample7-stem-music.wav`, `snd/sample7-stem-effects.wav`,
  `snd/sample7-stem-dialogue.wav`.
- **Score render:** `snd/cue_s7.wav`.
- **Report:** `snd/sample7-report.json`.

**Re-render** (about 30 s total):
1. Score: `python3 production/tools/music/sample7_score.py SCRATCH/s7/snd/cue_s7.wav`
2. Mix: `python3 production/tools/sfx/sample7_mix.py SCRATCH/s7/snd/cue_s7.wav SCRATCH/s7/snd [--fx-times new.json]`

All effect times are named entries in `FX_TIMES` at the top of `sample7_mix.py`. If the picture moves,
pass a JSON with only the changed entries, e.g. `{"stamp": 1.25, "taps": [20.2, 20.6]}`. Effects are
on their own stem.

## Score (`production/tools/music/sample7_score.py`; all ours)
Themes: JAX = his D-Dorian swing head; MIRA = her Sa-Re-Ga-Pa-Dha cell on F and the santoor "clock".

| In | Out | What plays | Theme | Entry / exit |
|---|---|---|---|---|
| 0.0 | 3.6 | tanpura drone on F; santoor notes at 0.30 and 0.68, then air for the stamp and "Next."; one santoor note at 2.62 as she looks up | MIRA | drone swells in over 1.6 s, fades out 2.4–3.6 |
| 3.55 | 10.5 | Jax's colour on his walk: swung nylon guitar, pizz on his footfalls (softer as he slows), clarinet head 3.6–5.9 (before his first line), a small slowing echo of it at 9.95 | JAX | clarinet swells in over 0.8 s; walk section kept 2 dB down |
| 10.9 | ~12.5 | the stop: a soft guitar chord (D major) and one vibes note, left to ring out | JAX | natural ring-out, no cut |
| 12.5 | 17.4 | **no music** (her reading, his pitch, "You don't have an aunt") | | |
| 17.45 | 18.4 | bansuri "hm", two notes with a slide | MIRA | |
| 20.19, 20.58 | — | two very soft santoor notes doubling her finger taps | MIRA | |
| 22.2 | 27.3 | under the plea: guitar + pizz very low, clarinet head low, vibes sparkle after "Section twelve" (25.45), a soft chord as his hands come down (26.35) | JAX | clarinet swells in 22.3–23.0, out 25.6–27.2 |
| 27.3 | 29.25 | **no music** before and under "There are nine sections." | | |
| 29.25 | 31.3 | one sly low bassoon under his lean | | swells in 0.55 s, out by 31.3 |
| 32.2 | 37.5 | THE BUTTON on the almost-smile: bansuri cell G–A–C (slide into C), santoor run, harp, a warm F(add9) hold on violas, tanpura; rings into the picture's fade | MIRA | all swell in; out by 37.4 with the fade; button 3 dB down |

**Instruments:**
- VPO 3 (clarinet, pizz, bassoon, violas), VCSL (vibes, concert harp), FreePats guitar.
- Our synthesised tanpura, santoor and bansuri (`worldsynth.py`).
- Room: Voxengo Scala Milan Opera Hall IR.
- Licences are in `assets/audio-sources.json`. No new sources.

## Effects (`production/tools/sfx/sample7_mix.py`, own stem)
| Time (s) | Effect | Source | How the time was set |
|---|---|---|---|
| 0–37.5 | hall room tone: 2 real beds + our hall tone + fluorescent hum, high-passed; fades in 0.6 s, out 1.5 s | CC0 Freesound (qreiff, Sheyvan, kyles) + ours | — |
| 1.21 | the routine stamp: layered stamp (real rubber stamp, our thunk, real desk bang, ink tack), high-passed so it is lighter than the SEIZED stamp, placed slightly right and back | CC0 + ours (`fx3.stamp`) | **from the picture**: the paper's lowest point in the wide is at 1.21 s (frames 29–30) |
| 1.88 | page turn | CC0 paper rustling | picture: the paper leaves at 1.9–2.4 s |
| 3.40–5.62 | 5 steps, walk pass (closer), cloth before each step, strap tick every 2nd step | CC0 shoe steps, CC0 cloth, our synthesised strap tick | builder's walk cycle (`s7.py`: contact every 1/1.8 s from 3.4) |
| 6.00–10.44 | 9 steps, tracking shot, softer as he slows; strap ticks | same | same cycle from 6.0 |
| 10.90 | the stop: soft shoe scuff + cloth | CC0 step (low-passed) + cloth | shot list / builder stop = 10.9 |
| 13.15, 16.45, 22.15, 25.0, 26.35, 29.25 | Jax cloth: pitch, retort, plea up, the "Section twelve" beat (louder), hands down, lean | CC0 cloth | builder keys (plea 22.1–23.2, beat 24.9–25.5, down 26.3–27.15, lean 29.2–29.6) |
| 2.55, 18.15 | Mira cloth: looks up, lifts the form | CC0 cloth | builder keys |
| 18.2 / 19.45 | form lift rustle / form settles | our paper slip / paper card tap | builder: form rises 18.1–19.2, settles 19.45 |
| **20.19, 20.58** | the two finger taps (desk-knock transient, high-passed) | CC0 desk bang | **from the picture**: hand-motion tracking gives tap extremes at 20.19 and 20.58 (pauses 20.19, 20.40, 20.60, 20.82). The shot list's 19.8 / 20.1 are early: the hand is not in frame until about 20.0. |
| 29.35 | a very quiet counter creak on the lean | CC0 office chair creak, filtered | builder lean key |

**Not checked:**
- The stamp and tap frames were read from motion measurements, not by eye on full-size frames. The two
  tap contacts could be the other pair of motion extremes (20.40 / 20.82). If so, send
  `{"taps": [20.40, 20.82]}`.
- No effect in this mix needs a new licence decision.

## Dialogue
- **Stems:** as named in the shot list (`s6/dialogue`, recast Mira D2, Jax Kokoro). Cross-correlation
  with the picture's guide audio: **0.0 ms offset**.
- **Mira, lighter chain.** No preset was recorded for the "lighter chain"; this is my reading of it,
  because her recast voice is already light (<250 Hz 11 %): high-pass 80 Hz, no low-mid cut,
  +1.2 dB at 3.2 kHz, 2:1 compression, light de-ess at 6.5 kHz.
- **Jax, the v3 chain:** high-pass 95 Hz, −2.5 dB at 220 Hz, +2.5 dB at 3.2 kHz, +1.5 dB air, 3:1,
  de-ess at 5.5 kHz.
- **Level and room:** every line at −23 LUFS before the master. Hall: Masonic Lodge IR at −21 dB,
  high-passed at 300 Hz (the sample 5 mix used −15).
- **Placement:** wide: Mira +0.2. Over-the-shoulder: Mira +0.15, Jax −0.25. Close-ups and the walk: centre.
- **Ducking:** speech-band ducking of the score (−9 dB in 0.9–4.5 kHz, −3.5 dB elsewhere), with a slow
  release (0.6 s) so it does not pump. Lines under 12 dB had the music eased down around them:
  "Next." 0.7 dB, the plea line 5.5 dB.

## Measured (master WAV)

| Measure | Value |
|---|---|
| Integrated loudness | **−16.1 LUFS** (pyloudnorm −16.06; ffmpeg EBU R128 −16.0) |
| True peak | **−2.2 dBTP** |
| Loudness range | 4.6 LU |
| Stems | music −22.2, effects −33.6, dialogue −15.1 LUFS |
| First / last 10 ms | −64.8 / −73.1 dBFS (no click at either edge) |

**Speech-band (1–4 kHz) clarity per line, dB:**

| Line | Text | dB |
|---|---|---|
| L01 | Next. | 12.4 |
| L02 | There's no one else here. | 21.2 |
| L03 | It's procedure. Next. | 17.6 |
| L04 | Parcel, one… | 17.4 |
| L05 | Here's my situation… | 26.6 |
| L06 | You don't have an aunt. | 30.3 |
| L07 | You don't know that. | 24.5 |
| L08 | Your form says next of kin: none. | 13.1 |
| L09 | She's very distant… Section twelve. | 12.3 |
| L10 | There are nine sections. | 27.1 |
| L11 | Which is why twelve is so exclusive. | 16.7 |

**Music level by passage** (music stem, 0.25 s windows):

| Passage | dBFS RMS |
|---|---|
| establish 0–3.4 | −21.8 to −32.6 |
| walk 3.4–6.2 | −18.5 to −24.6 (no dialogue until 6.25) |
| 12.5–17.4 | −39.5 at most, ringing down to −92 |
| under the plea | −28.5 to −41 |
| 27.3–29.2 | −42 at most (the plea's tail), down to −67 |
| button 32.3–37.5 | −20.7 at most after the 3 dB trim |
| end | about −64 |

## Listen for
- Do the entries and exits now feel eased? The plucked notes (guitar, santoor, pizz) start sharply by nature.
- Is the walk music too present before his first line?
- Do the steps sit on his feet?
- Is the button on the almost-smile small enough?
- Does the hall reverb keep the words crisp?
- Do the synthesised tanpura, santoor and bansuri sound fake? They can be swapped for VPO flute and VCSL vibes.
