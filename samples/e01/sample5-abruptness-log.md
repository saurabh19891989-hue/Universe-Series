# Sample 5 — abruptness log (frame-level diagnosis for sample 6)

Source: 1080p picture master of E01-sample5 (24 fps, 3,898 frames). Method: per-frame luma difference on the picture area (subtitles excluded), compared with the median of the 12 surrounding frames (a spike = more than 4x local motion), plus every pose key, mouth key, cut and camera key read from `production/tools/toon/s5_stage.py` / `s5_build.py`, and single frames looked at around the worst ones. Grain floor ≈ 0.8 (bright) / 0.4 (dark) mean grey levels per frame.

## Summary

- Shot cuts: 36, all hard cuts; 2 jump three or more framing sizes; 25 land on or leave a still moment; 5 go in or out of the cutaway/inserts with no transition.
- Pose swaps: 27 (Jax 14, Mira 11, Noakes 2), every one a 1-frame redraw plus a squash pop; only 3 have a drawn in-between (Jax point, Jax finger, Mira stamp) and those play for 2 frames only.
- Mouth shapes: 752 Rhubarb shape changes, every one a hard 1-frame swap (no in-between), and the shape size ignores loudness: 31 jumps go straight between closed and the widest shape; quiet lines (Mira 3-06 'You don't have an aunt', 3-20, Baron 21-22) use the same wide D/C shapes as loud ones, so dry lines read as shouts.
- Brows/blinks: brow keys snap in over 0.25 s with an overshoot ('snap' ease) — reads as a twitch; blinks are 3 frames, fully closed for 1, on a fixed random clock unrelated to speech.
- Heads: tilt = 0.8° noise + 2° × loudness × sin(6t): wobble tied to loudness, not to stressed words; reads as jitter on long lines (Baron 21-10/21-11, Jax 3-09).
- Real NASA plate in Part B and the title is stepped: played at 0.5 speed by repeating each plate frame twice (detected as a 2-frame cadence at 75.2–76.6 s and 145.3–147.8 s — the 3-second silence is a visible stutter).
- Holds that read as frozen: the notebook insert 54.33–55.29 (23 frames: writing finished, only grain moves); the knee-up tracking walk end 15.62–16.46 (20 frames: walk stops, camera stops, then pose pops).
- Cutaway: hard cut in at 109.47 and out at 128.21; the cannon flash adds +35% brightness for 4 frames (110.25 / 110.42 spikes); the 'rode it home' insert cuts in and out hard at 129.9 / 131.9 inside a Baron close-up.
- Walk: the full-body pass is 2.2 s, Jax enters from the frame edge; drawings from two sheets differ in size (rescaled) and line weight, so the figure pulses; contact switches without a shared foot jump up to 80 px (sheet scale).

## Worst five

1. **1:22–2:41 mouths everywhere** — 752 hard 1-frame mouth swaps, loudness-blind; quiet lines look shouted (Mira 0:18.4 'You don't have an aunt').
2. **0:48.08–0:48.12 the stamp** — Mira wind-up → slam is two hard redraws in 2 frames plus 14-px camera shake: Δ 26.6 and 32.6 (33–39% of the frame changes at once).
3. **Every two-shot pose swap (0:16–0:52, 0:55–1:15)** — 1-frame whole-body redraws with a squash twitch; arms teleport.
4. **2:10.08 and 2:12.08 'rode it home' insert** — hard cuts from a helmet close-up to the engraving and back (Δ 74, 58% of the frame), mid-sentence.
5. **2:24.9–2:27.9 the silence + 1:15–1:17 title** — the real plate stutters on a 2-frame cadence (held plate frames), the one shot where nothing else moves.

## Every cut

| time | cut | frames | why it reads as abrupt |
|---|---|---|---|
| 0:07.24 | cut A01 → A02 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 0:09.44 | cut A02 → A03 | 1 frame | hard cut, not on movement |
| 0:16.46 | cut A03 → A04 | 1 frame | outgoing shot is nearly still at the cut |
| 0:18.40 | cut A04 → A05 | 1 frame | hard cut, not on movement |
| 0:20.49 | cut A05 → A06 | 1 frame | outgoing shot is nearly still at the cut |
| 0:21.91 | cut A06 → A07 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 0:24.45 | cut A07 → A08 | 1 frame | hard cut, not on movement |
| 0:32.85 | cut A08 → A09 | 1 frame | hard cut, not on movement |
| 0:37.35 | cut A09 → A10 | 1 frame | outgoing shot is nearly still at the cut |
| 0:38.45 | cut A10 → A11 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still; hard cut into/out of a different picture world (no transition) |
| 0:40.05 | cut A11 → A12 | 1 frame | hard cut into/out of a different picture world (no transition) |
| 0:42.37 | cut A12 → A13 | 1 frame | hard cut, not on movement |
| 0:43.91 | cut A13 → A14 | 1 frame | outgoing shot is nearly still at the cut |
| 0:51.52 | cut A14 → A15 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still; hard cut into/out of a different picture world (no transition) |
| 0:55.33 | cut A15 → A16 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still; hard cut into/out of a different picture world (no transition) |
| 1:05.71 | cut A16 → A17 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still; hard cut into/out of a different picture world (no transition) |
| 1:06.71 | cut A17 → A18 | 1 frame | outgoing shot is nearly still at the cut; hard cut into/out of a different picture world (no transition) |
| 1:10.67 | cut A18 → A19 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 1:13.00 | cut A19 → A20 | 1 frame | outgoing shot is nearly still at the cut |
| 1:15.00 | cut A20 → T01 | 1 frame | hard cut into/out of a different picture world (no transition) |
| 1:17.00 | cut T01 → B01 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still; hard cut into/out of a different picture world (no transition) |
| 1:20.70 | cut B01 → B02 | 1 frame | scale jump rim_wide → rim_baron (×4); outgoing shot is nearly still at the cut; incoming shot starts still |
| 1:26.67 | cut B02 → B03 | 1 frame | hard cut, not on movement |
| 1:28.50 | cut B03 → B04 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 1:39.53 | cut B04 → B05 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 1:49.47 | cut B05 → B06 | 1 frame | outgoing shot is nearly still at the cut; hard cut into/out of a different picture world (no transition) |
| 2:08.21 | cut B06 → B07 | 1 frame | hard cut into/out of a different picture world (no transition) |
| 2:09.43 | cut B07 → B08 | 1 frame | hard cut, not on movement |
| 2:16.35 | cut B08 → B09 | 1 frame | hard cut, not on movement |
| 2:17.89 | cut B09 → B10 | 1 frame | incoming shot starts still |
| 2:24.94 | cut B10 → B11 | 1 frame | outgoing shot is nearly still at the cut; incoming shot starts still |
| 2:27.94 | cut B11 → B12 | 1 frame | scale jump rim_earth → rim_baron (×4); outgoing shot is nearly still at the cut |
| 2:33.48 | cut B12 → B13 | 1 frame | same framing cut to same framing (jump cut); outgoing shot is nearly still at the cut; incoming shot starts still |
| 2:35.36 | cut B13 → B14 | 1 frame | outgoing shot is nearly still at the cut |
| 2:36.02 | cut B14 → B15 | 1 frame | incoming shot starts still |
| 2:39.24 | cut B15 → B16 | 1 frame | outgoing shot is nearly still at the cut |

## Every pose swap

| time | change | frames | why |
|---|---|---|---|
| 0:09.44 | Jax: pose swap J5_stop → walkknee | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=71.2 |
| 0:15.42 | Jax: pose swap walkknee → Jk_elbow | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=4.8 |
| 0:20.64 | Jax: pose swap Jk_elbow → Jk_inb_point | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=5.9 |
| 0:20.73 | Jax: pose swap Jk_inb_point → Jk_point | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=7.3 |
| 0:21.81 | Jax: pose swap Jk_point → Jk_elbow | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=1.0 |
| 0:24.64 | Jax: pose swap Jk_elbow → Jk_far | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=2.3 |
| 0:26.80 | Jax: pose swap Jk_far → Jk_whisper | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=3.1 |
| 0:31.29 | Jax: pose swap Jk_whisper → Jk_inb_finger | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=5.5 |
| 0:31.38 | Jax: pose swap Jk_inb_finger → Jk_finger | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=4.2 |
| 0:35.67 | Jax: pose swap Jk_finger → Jk_whisper | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=8.1 |
| 0:37.75 | Jax: pose swap Jk_whisper → Jk_listen | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=1.2 |
| 0:42.57 | Jax: pose swap Jk_listen → Jk_shrug | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=6.6 |
| 0:43.61 | Jax: pose swap Jk_shrug → Jk_listen | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=1.8 |
| 0:48.95 | Jax: pose swap Jk_listen → Jk_salute | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=7.6 |
| 0:09.44 | Mira: pose swap Mk_stamp → Mk_over | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=71.2 |
| 0:22.11 | Mira: pose swap Mk_over → Mk_form | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=1.8 |
| 0:24.74 | Mira: pose swap Mk_form → Mk_over | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=7.5 |
| 0:37.35 | Mira: pose swap Mk_over → Mk_look | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=72.0 |
| 0:38.45 | Mira: pose swap Mk_look → Mk_type | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=55.9 |
| 0:44.01 | Mira: pose swap Mk_type → Mk_look | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=6.0 |
| 0:47.55 | Mira: pose swap Mk_look → Mk_inb_up | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=5.1 |
| 0:47.63 | Mira: pose swap Mk_inb_up → Mk_stampup | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=7.6 |
| 0:48.01 | Mira: pose swap Mk_stampup → Mk_slam | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=26.5 |
| 0:49.20 | Mira: pose swap Mk_slam → Mk_over | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=8.9 |
| 0:51.52 | Mira: pose swap Mk_over → Mk_write | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=132.3 |
| 1:05.71 | Noakes: pose swap N5_lean → N5_board | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch (not visible: close-up); Δ=64.6 |
| 1:13.00 | Noakes: pose swap N5_board → N5_lean | 1 frame (+0.45 s squash-pop) | whole body redrawn in one frame; arms, hands and costume details jump; the squash pop on top reads as a twitch; Δ=72.0 |

## Measured spikes (more than 4× local motion)

| time | shot | Δ | local | area changed |
|---|---|---|---|---|
| 0:22.25 | A07 cu_mira | 6.67 | 1.2 | 6.6% |
| 0:23.25 | A07 cu_mira | 7.8 | 1.85 | 7.8% |
| 0:23.29 | A07 cu_mira | 7.36 | 1.76 | 7.6% |
| 0:24.75 | A08 cu_jax | 7.51 | 1.86 | 9.0% |
| 0:25.92 | A08 cu_jax | 8.61 | 1.99 | 10.5% |
| 0:29.46 | A08 cu_jax | 7.24 | 1.54 | 8.4% |
| 0:41.04 | A12 cu_mira | 5.03 | 1.22 | 4.8% |
| 0:44.04 | A14 two_shot | 6.04 | 1.05 | 5.6% |
| 0:48.08 | A14 two_shot | 26.55 | 5.45 | 33.4% |
| 0:48.12 | A14 two_shot | 32.62 | 7.82 | 39.2% |
| 1:15.17 | T01 title | 3.18 | 0.6 | 1.6% |
| 1:15.25 | T01 title | 3.1 | 0.69 | 1.5% |
| 1:15.50 | T01 title | 2.86 | 0.41 | 1.1% |
| 1:15.58 | T01 title | 2.85 | 0.4 | 1.1% |
| 1:15.83 | T01 title | 2.94 | 0.41 | 1.2% |
| 1:15.92 | T01 title | 2.93 | 0.4 | 1.3% |
| 1:16.17 | T01 title | 2.9 | 0.4 | 1.1% |
| 1:16.25 | T01 title | 2.86 | 0.39 | 1.1% |
| 1:16.50 | T01 title | 2.85 | 0.42 | 1.1% |
| 1:16.58 | T01 title | 2.83 | 0.49 | 1.1% |
| 1:50.25 | B06 cutaway | 69.13 | 5.95 | 86.1% |
| 1:50.42 | B06 cutaway | 66.62 | 8.5 | 84.7% |
| 2:10.08 | B08 rim_baron | 74.25 | 3.46 | 58.2% |
| 2:12.08 | B08 rim_baron | 73.51 | 3.59 | 57.6% |
| 2:25.33 | B11 rim_earth | 2.77 | 0.48 | 1.1% |
| 2:25.42 | B11 rim_earth | 2.75 | 0.52 | 1.0% |
| 2:25.67 | B11 rim_earth | 2.77 | 0.48 | 1.0% |
| 2:25.75 | B11 rim_earth | 2.77 | 0.53 | 1.0% |
| 2:26.00 | B11 rim_earth | 2.75 | 0.49 | 1.0% |
| 2:26.08 | B11 rim_earth | 2.73 | 0.54 | 1.0% |
| 2:26.33 | B11 rim_earth | 2.77 | 0.5 | 1.0% |
| 2:26.42 | B11 rim_earth | 2.74 | 0.54 | 1.0% |
| 2:26.67 | B11 rim_earth | 2.81 | 0.48 | 1.1% |
| 2:26.75 | B11 rim_earth | 2.82 | 0.53 | 1.2% |
| 2:27.00 | B11 rim_earth | 2.76 | 0.45 | 1.0% |
| 2:27.08 | B11 rim_earth | 2.76 | 0.51 | 1.0% |
| 2:27.33 | B11 rim_earth | 2.8 | 0.45 | 1.0% |
| 2:27.42 | B11 rim_earth | 2.79 | 0.5 | 1.1% |
| 2:27.67 | B11 rim_earth | 2.78 | 0.44 | 1.1% |
| 2:27.75 | B11 rim_earth | 2.8 | 0.47 | 1.1% |

## Camera

- Camera keys ease in-out over the whole shot (fine) but every shot holds the same zoom at the cut, so cuts never ride a move.
- 0:40.6–0:40.9 Mira look: 'snap' punch-in 2.02→2.18 in 0.2 s with overshoot — reads as a jolt.
- 0:48.05 stamp shake 12 px decaying over 0.4 s at 70/83 Hz — reads as a glitch, not a bump.
- Close-ups are fixed framings (no push-ins on important lines).

## Not measured

- Sound sync of each mouth shape (nobody listened).
- Small pops inside a 1.0–2.0 Δ range (below the detector) were sampled by eye only around the stamp, Jax's close-up gestures and the walk.