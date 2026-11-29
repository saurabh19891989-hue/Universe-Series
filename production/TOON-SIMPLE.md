# TOON SIMPLE: flat-style face rig (fallback to the painted style, 29 Nov)

Sample: `samples/e01/E01-sample6-facetest-simple-720p.mp4` (21.5 s, same five lines, stems and timing as
`E01-sample6-facetest-720p.mp4`, so the two can be compared side by side). Designs and charts:
`samples/e01/E01-sample6-simple-designs.jpg`. Frames: `samples/e01/sample6-facetest-simple-frames/`.
Code: `production/tools/toon_simple/`. Scratch (pictures, rig, frames, strips, measurement):
`${SCRATCH}/simple/`.

## The style
It's our own flat TV action-adventure look: bold, even black ink outlines, flat colour with one hard-edged
shadow tone, angular planes on the face and very few interior lines. Each prompt carries the style line
(`STY` in `pictures.py`). It names no show, studio or character. The characters keep variant B's hair,
skin, costume colours and props. Jax's stubble is a single flat, darker jaw tone with a clean edge. The Baron
has the clear bubble helmet with the tricorn strapped on top and pale grey gloves with gold cuffs.

## How the rig is built
1. **Design sheet** (1 picture per character), made with the locked master and variant B as references.
2. **Waist-up base** on green (1 picture), made with the design sheet as the reference.
3. **Blank head** (1 picture): an edit of the base with the eyes, brows and mouth removed, leaving flat skin.
   This becomes the one fixed head drawing. The Baron keeps his moustache. Under it the face is filled with
   flat skin in code (`face_under` in `rigs.json`), so the moustache becomes its own layer that can lift.
4. **Gesture drawings** (3–8 per character): edits of the blank base that change only the arms. `prep.py`
   registers each one to the base (ORB+RANSAC, then ECC). The base pixels stay wherever the drawing did not
   really change, and the head area is always the base head, so the head never boils between gestures.
   One tap in-between (`g5t`) is code-made: the drawn arm turned 1.6° about the elbow.
5. **Features are vector shapes drawn in code** (`face.py`, Skia), in the character's own colours, at frozen
   anchors in `rigs.json` (picture px; the head canvas is 2x):
   - Mouth chart of 10 shapes: X rest, S smile, A closed M/B/P, B teeth together, C open, D wide,
     E slightly round, F small round, G F/V (lip under the top teeth), H L/tongue up. Each one has teeth,
     tongue and lip bands clipped inside the opening. Mira's lips are flat bands of constant colour. The size
     follows loudness (0.82–1.2).
   - Eyes: white, iris and pupil with a catch-light (gaze travels ±0.42 of the eye width), an upper lid that
     travels from −0.15 (wide) to 1 (closed) and clips the white, and liner fixed to the lid (Mira's wing,
     Jax's flick).
   - Brows: raise, tilt (worried), knit (cross) and asymmetry. The Baron's brows are bushy and drawn with tufts.
   - Jaw: a purely vertical warp of the chin area (`jaw_warp`); x is never touched. The Baron's moustache
     lifts vertically with the open shapes.
6. The finished character picture moves as ONE image (nod and tilt from loudness, a slow push-in) in
   `render.py`.

**Acting rules in `render.py`:** each line has one held expression; blinks are 5 lid steps and fall only in
pauses; gaze and brow changes ease over 3–4 frames; mouths come from Rhubarb cues (`${SCRATCH}/s6/lips`)
and run one frame ahead of the sound on twos, with closures and F/V always landing; a jump of 2+ sizes gets
a B or C in-between; the quiet lines never open to D; gesture drawings play on twos.

## Measurement (`measure.py`, all 516 frames)
Head-canvas px (2x); divide by 2 for picture px.

| | mouth centre − nose-base x | chin x shift | nose x shift | jaw drop (vertical) |
|---|---|---|---|---|
| Jax | ≤ 1.0 | ≤ 0.31 | 0.00 | up to 4.7 |
| Mira | ≤ 1.0 | ≤ 0.16 | 0.00 | up to 5.5 |
| Baron | ≤ 1.0 | ≤ 0.09 | ≤ 0.16 | up to 7.5 |

The 1.0 comes from rounding the bounding box of anti-aliased shapes. The anchor is the same number in every
frame.

## Cost
- **Pictures in this test:** 34 Codex runs, none failed: 3 design sheets, 3 bases, 5 blanks (2 redone after a
  reference mix-up between parallel jobs; fixed with one folder per job), 22 gesture drawings and
  in-betweens (1 unused), 1 hall. Per character: Jax 8, Mira 16 (her form had to be redrawn twice for
  consistency), the Baron 9. Codex 5-hour window 29% → 48%
  (shared with the other builder in the same window), weekly 29% → 32%.
- **Hours per character, once the engine exists:** about 1–1.5 h. Pictures take about 10 min (4 at a time),
  reading anchors from gridded crops about 15 min, tuning brows, mouth size and colours on the chart about
  20 min, and checking and redoing gestures about 30 min. A new gesture costs 3–5 pictures (key plus
  in-betweens as edits of the blank base).
- **Mouth and eye sets cost no pictures at all.** They are code, so a new expression is a parameter.
- **Render:** 516 frames at 1080p in 2.7 min wall on 4 workers (about 7.5 s per second of video).

## What it makes easy
- The face cannot come apart. There is one head drawing, and the features are clean shapes on flat skin, so
  there is no patch, seam or colour step and nothing to match. The measurement shows it.
- Any mouth, blink, gaze or brow at any frame, at no picture cost; timing can be re-cut freely.
- Gestures are whole drawings in the same flat style, so hands match the character. Fingers were counted on
  the keys: 5 each.

## What it costs in look
- Less depth and less "film star" glamour than the painted variant B. The faces read as a TV cartoon, not a
  feature. The leads are still handsome, but the effect comes from shape and colour, not shading.
- The flat features sit very slightly cleaner and thinner than the model's own ink. Jax's brows had to be
  thickened to match his drawn line weight.
- Only one head angle per character so far. Turns need a second blank head and anchors for each angle.
- Gesture drawings still come from the picture model, so small costume drift between keys (strap, chain)
  shows when they swap. It is visible on Mira's tapping arm.

## Known gaps in this test
- The Baron's raised finger holds still between the rise and the drop, with one small dip on "rounder".
- The Jax plea swaps between 3 drawings with one in-between; arm drawings still pop slightly at each swap.
- The subtitles run over the Baron's coat; they are readable but sit on busy colour.
- Nobody has listened to the audio. It is the same stems as the painted test, mixed to −16 LUFS.
