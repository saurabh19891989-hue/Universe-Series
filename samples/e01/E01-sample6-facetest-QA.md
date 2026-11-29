# E01 sample 6 face test — independent frame-level QA

Clip: `samples/e01/E01-sample6-facetest-720p.mp4` (1280x720, 24 fps, 484 frames, 20.17 s).
Reviewer: independent QA critic (did not build the clip). Date: 29 Nov.

**Method.** Every frame was exported as a PNG. For each shot I made enlarged face strips and
hand strips at 12 fps, then read single frames at full size and at 2–3x wherever a strip
showed a change. I ran a contrast-stretch on skin areas to find paste seams, and measured
frame-to-frame motion of the face and hand areas to find pops and frozen stretches. I compared
the faces with the approved variant-B designs and with the AFTER segments of
`E01-sample6-proof-720p.mp4`. **I did not hear the audio.** Lip-sync was judged only from the
order of the mouth shapes against the burned-in subtitle words.

Shots (frame numbers start at 0; time = frame / 24):

| # | Frames | Time | Content |
|---|---|---|---|
| 1 | 0–86 | 0.00–3.62 | Mira, "You don't have an aunt.", lifts the form and taps it |
| 2 | 87–191 | 3.62–8.00 | Jax, "Then you'll appreciate the Lunar Courier Exemption. Section twelve.", open-palm plea |
| 3 | 192–273 | 8.00–11.41 | Mira, "Your record isn't late, Captain. It's blank." |
| 4 | 274–331 | 11.42–13.79 | Jax, "You don't know that.", eyes slide away |
| 5 | 332–483 | 13.83–20.17 | Baron in helmet, "So I stood by our biggest cannon…", raised finger, fade out |

## Defect table

| # | Shot | Frames (time) | What | Severity | Suggested fix |
|---|---|---|---|---|---|
| 1 | 2, 4 | 98–100, 113–134, 140–141, 168–172, 288–293 (4.1 s, 4.7–5.6 s, 12.0–12.2 s) | **Paste seam on Jax's open mouth shapes.** On the wide open shapes the moustache is redrawn lower. A faint ghost of the old moustache stays above it on the far side, and a thin dark vertical line plus a pale strip cut through the moustache end at the cheek edge. The nostril line is also redrawn, darker and a different shape, so the nose changes whenever he opens his mouth. Worst at f288–292. Evidence 01. | BLOCKER | Make the mouth patch mask stop below the nose and inside the cheek contour. Re-register the open cells so the moustache top stays where the rest cell has it, or keep the base moustache on top and move only the lips. |
| 2 | 2, 4 | f113, f121–133, f289–292 | **Jax's chin tuft disappears** on the open shapes. Under the lower lip there is bare skin where the soul patch is on the rest and EH shapes (f112, f153). This is the stubble-that-changes problem. Evidence 02. | NOTICEABLE | Repaint the chin tuft into the open-mouth cells, or keep the base chin layer over the patch below the lower lip. |
| 3 | 4 | 274–307 (11.4–12.8 s) | **Jax's 'wide' eye state has a smudged near brow.** The top edge is soft, with a dark blur halo, while the far brow is crisp. It is on screen for 1.4 s in close-up, on the reaction beat. Evidence 03. | BLOCKER | Re-cut the wide-eye cell with a hard alpha on the brow (no feather on the line art), or keep the base brows and move them as a separate layer. |
| 4 | 1 | 56–58, 62–64, 68–70 (2.3–2.9 s) | **Mira's tapping hand floats.** In the in-between drawing "t2" the pointing hand sits in front of her shoulder pad with no wrist or arm, and there is a grey smear behind the finger. In the next drawing (f59–61) the hand is a different size, with sleeve and cuff. The hand pops in at f56 and vanishes in one frame at f71. Evidence 04. | BLOCKER | Redraw t2 with the forearm and cuff entering from lower right, the same size as the tap drawing. Add one drawing coming in and one going out (on twos) instead of the hand appearing and disappearing. |
| 5 | 4 | 307→308 (12.8 s) | **Jax's eyes and brows snap** in one frame from wide-eyed and looking up to narrowed and looking left. The brows jump lower and get heavier. With no in-between it reads as a pop rather than "eyes slide away". Evidence 05. | NOTICEABLE | Add 1–2 in-between eye drawings (half-way gaze, brows half-way), or play the old eyes for 2 frames with the gaze moving. |
| 6 | 4 | 313–318 (13.0–13.25 s) | **Jax's blink half-states look the wrong way.** Before and after the blink he looks left. The "e34", "near" and "half" blink drawings (f314, f318) have the irises looking forward and right, so his gaze flicks right and back during the blink. Evidence 05. | NOTICEABLE | Make blink in-betweens per gaze direction, or skip the blink inside the look-away. |
| 7 | 2 | 152–158 (6.3–6.6 s) | Same issue on Jax's mid-line blink. The open eyes look up and right; the blink half-states look down and right, and after the blink (f157 onward) the gaze sits lower than before. The blink is slightly lopsided (f153: one lid nearly shut, the other half). | MINOR | Blink drawings matched to the current gaze. |
| 8 | 1 | 9–21 (0.38–0.88 s) | **Mira's "down" glance snaps in and out** with no in-between (f9 in, f22 out). It overlaps the start of her line, so for f16–21 she has heavy half-lowered lids and a wide-open "AH" mouth on "You". At full size that reads as a sigh or yawn, not a dry line. | NOTICEABLE | Start the glance before the line and return before she speaks, with a 2-frame in-between. Use a smaller, rounder shape for "You". |
| 9 | 1 | 10–16 (0.42–0.67 s) | The form rises in 4 drawings over 8 frames. Its angle and size change a lot from drawing to drawing (about 30° and about 180 px between f12 and f14), so it snaps up rather than arcs. The hand only appears from f12. | NOTICEABLE | Add 2 in-betweens on the arc, or keep the paper's rotation steady and move it along a curve. |
| 10 | 2 | 97–106 (4.0–4.4 s) | **Jax's plea hands pop up** from the bottom edge. The first in-between is fully off screen, so in effect there are 3 drawings in about 5 frames. There are no forearms (wrists cut by the frame edge). The burned-in subtitle sits across both palms for the whole gesture. Evidence 08. | NOTICEABLE | Start the hands visible lower in frame on an arc (elbows out). Raise the subtitle or lower the hands so text never crosses the hands. |
| 11 | 2 | 105–174 (4.4–7.25 s) | Jax's plea hands then hold one drawing for 2.9 s. Their only motion is the head nod: about 1–2 px up-and-down hops at f107, 129, 158, 163, 169, as if they were fixed to the head. | MINOR | Add a small settle or a second plea drawing on the stress word ("Section twelve"). Do not drive the hands with the head nod. |
| 12 | 3 | 192–273 (8.0–11.4 s) | **Mira's heavy-lidded "e34" eyes stare** for the whole 3.4 s shot with no blink and no gaze change. Then the after-line blink starts at f272 and the shot **cuts on her closed eyes** at f273→274. Evidence 06. | NOTICEABLE | Blink mid-shot at the comma ("late, / Captain"), and keep a post-line blink at least 6 frames before the cut (or after it, off-screen). |
| 13 | 3 | 204–214 (8.5–8.9 s) | On "Your record" Mira's mouth alternates EH and a large dark open shape (f204–206, f210–214). For a "soft line" with lowered lids, the open cell looks too big and dark, and it reads as breathy or sultry. | MINOR | Use the medium open cell for her quiet lines. Lighten the mouth-interior colour of her widest cell. |
| 14 | 3 | 234–235, 247–248 | The closures on "Captain" (P) and "blank" (B) land. The closed M/B/P cell is narrower and slightly tilted, so for those 2 frames the mouth looks pursed and steps about 5 px sideways against the nose. | MINOR | Re-register the closed cell on the corner points of the rest cell. |
| 15 | 1 | 24–44 | "have an aunt" plays as one teeth-showing EH grin for about 20 frames with small changes. There is no F/V shape on "have". It reads as a smiling talker, which suits the character, but there is little articulation. | MINOR | Add the F/V cell (lower lip tucked under the teeth) to the chart. |
| 16 | 5 | 356–461 (14.8–19.2 s) | **The Baron's raised finger is frozen** for 4.4 s. It is the same drawing in every frame, and only the face moves. Of all five shots, this is where a viewer would most clearly feel a still picture. | NOTICEABLE | Give the finger 2–3 accents (small wag on "biggest", a jab on "fired", a lift on "ball") as extra drawings on twos. |
| 17 | 5 | 349 (14.5 s) | The Baron's hand pops in at f349, already pointing sideways at mid-frame. The glove is smaller in the first in-between than in the final pose (mild boil in size from h1 to the final drawing). | MINOR | One more drawing lower and nearer the body. Keep the glove scale fixed across the drawings. |
| 18 | 5 | 389–402, 405–423 (16.2–17.6 s) | The Baron holds a clenched-teeth EH grin under the moustache for 14 and then 19 frames in the middle of a line full of B/M/P. Closures do occur elsewhere (f338–342, 355–356, 362–363, 383–388, 424–426, 431–433), but this stretch reads as a grimace rather than talking. | NOTICEABLE | Check the lip track for this stretch ("…when it fired, I jumped…"). Shorten EH holds to 4 frames at most, with a slack open shape between them. |
| 19 | 5 | 436–437 (18.2 s) | The L-shape cell shows the tongue lifted and pushed out to one side. At 2 frames it passes, but if it is held any longer it will read as a raspberry. | MINOR | Pull the tongue back behind the upper teeth in the L cell. |
| 20 | 5 | 383–387, 452 | **The Baron's blink changes the eye design.** The round, bug-eyed blue "wide" eyes become a narrow smiling squint with a different brow shape and position for the e34 and half states. The far eye almost disappears. It reads as a twitch or squint, not a blink. The freckles and forehead creases inside the eye patch also shift slightly. Evidence 07. | NOTICEABLE | Draw the Baron's blink in-betweens from the wide-eye cell (same lids, same brows), or blink from his normal "open" eyes. |
| 21 | 5 | whole shot | Likeness drift: variant B's Baron has crinkled, smiling, narrow eyes. The test uses a "wide" round-eyed state for the whole shot, and with the long neck that makes him look manic rather than twinkly. His glove is brown leather here and white/grey in the earlier proof. | MINOR | Use his normal smiling eyes as the base mood and keep "wide" for one beat. Pick one glove colour and lock it in CHARACTER-LOCKS. |
| 22 | all | — | Head nods and the push-in move smoothly (sub-pixel per frame, no jitter found). No seams were found around Mira's mouth or eyes, even at 6x contrast. The cuts at f87, f192, f274 and f332 land on held poses, except the blink cut in row 12. | — | (No defect: these were checked.) |

## Per-shot verdicts (as a viewer would put it)

1. **Mira, dry line:** her face reads as a talking character and stays her face. The lips are
   the same person in every shape, and there are no seams. The hands spoil it: the paper
   jerks up, and the second hand appears on her shoulder from nowhere, taps, and vanishes.
2. **Jax, fast sell:** he reads as talking, and the plea pose is right for him. But each time
   his mouth opens wide, his moustache jumps, a line appears at his cheek, his nostrils change
   and the beard under his lip disappears. You notice it once you have seen it. The hands shoot
   up and then hold rigid under the subtitle.
3. **Mira, soft line:** the best shot: lips consistent, closures land. Her heavy-lidded stare
   never blinks, though, and the shot cuts on her closed eyes.
4. **Jax, caught out:** the idea works. The wide-eyed look has a blurry eyebrow, the slide to
   the side is a one-frame snap, and the blink flicks his eyes the other way.
5. **Baron:** the most lively mouth of the five, and the helmet reads well. But the finger is
   a frozen statue for four seconds, there is a long gritted-teeth stretch, and his blink
   turns into a different pair of eyes.

## What the owner will most likely complain about (top five)

1. **Jax's mouth:** moustache and nose change and a seam line appears whenever he opens his
   mouth wide (shots 2 and 4). This is exactly "mouth needs the most work".
2. **Mira's second hand** popping in from nowhere with no arm (shot 1, about 2.3 s). This is
   "hands are different" and "abrupt".
3. **Eyes that snap or change design:** Mira's down-glance (0.4 s), Jax's slide-away (12.8 s),
   Jax's blinks looking the wrong way, the Baron's blink becoming a squint. Plus the smudged
   Jax brow (11.4–12.8 s).
4. **The Baron's frozen finger** (4.4 s) and his long gritted grin: stiff, "a picture, not
   animation".
5. **Abrupt gestures:** the form snapping up, Jax's hands popping up behind the subtitle, and
   the shot-3 cut on a blink.

## What is genuinely fixed compared with the proof (AFTER segments)

- **Pout and kiss mouths are gone.** The proof had Mira and Jax both in a pursed "kiss" on
  speech. Here every mouth shape reads as speech, and Mira's lips keep the same shape, colour
  and thickness across rest, EH, open and closed.
- **No blur or smear on props and hands.** The proof's tiny, motion-smeared white card and
  generic hand are replaced by a properly drawn form held by a hand of Mira's own skin tone,
  size and style (her hand matches her face colour). Jax's plea hands and the Baron's glove are
  full drawings, not pasted sprites.
- **The face is locked during gestures.** The head does not change between gesture drawings
  (the head-lock works: no face boil when arm drawings change).
- **Blinks are mostly placed between phrases**, not mid-word as in the proof (except the
  shot-3 end blink at the cut).
- **Closures on B/M/P happen** (e.g. Mira "Captain"/"blank", Baron several), which the proof
  did not reliably do.
- **Mira's eye states share one design** (same liner, lashes, iris size), unlike the proof.

## Overall

3 BLOCKERS, 10 NOTICEABLE, 8 MINOR. **Not ready to show the owner as it stands.** The three
blockers are all cheap to fix (two mask/cut problems on Jax's cells, one redrawn in-between
for Mira). After those, the eye in-betweens and the Baron's frozen finger are the next most
likely complaints. The face approach itself (one chart per character, registered) is clearly
better than the proof, and Mira is close to passable.

Not checked: audio (I cannot hear it; lip-sync timing was judged only from the order of shapes
against the subtitles); colour grading on other displays; anything outside this 20 s clip.

Evidence images (`samples/e01/sample6-facetest-QA/`):
01 Jax mouth seam, 02 chin tuft, 03 smudged brow, 04 Mira floating hand,
05 Jax eye snap and blink gaze, 06 Mira cut on blink, 07 Baron blink eyes, 08 Jax hands and
subtitle.
