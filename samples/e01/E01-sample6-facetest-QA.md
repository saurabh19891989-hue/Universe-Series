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

---

# Re-check (pass 2) — rebuilt clip, 29 Nov

Clip: the same path, rebuilt with recast dialogue (new lines). 1280x720, 24 fps, 516 frames,
21.5 s. The rows above refer to the old frame numbers. The pass-1 evidence images have been
replaced by the `p2-*` images in `samples/e01/sample6-facetest-QA/`.

**Method:** the same as pass 1. Every frame was exported. I made enlarged 12 fps and 24 fps face,
mouth, eye and hand strips per shot, read single frames at 2–4x wherever a strip changed,
contrast-stretched Jax's mouth and Mira's eyes to look for seams, and measured frame-to-frame
motion. **I did not hear the audio.** Lip-sync was judged only from the order of mouth shapes
against the subtitles.

New shots: 1 Mira f0–100 (0–4.2 s) · 2 Jax f101–239 (4.2–10.0 s, now a medium shot) ·
3 Mira f240–321 (10.0–13.4 s) · 4 Jax f322–383 (13.4–16.0 s) · 5 Baron f384–515 (16.0–21.5 s,
fade at the end).

## Row-by-row status

| Row | Was | Status now (new frames) |
|---|---|---|
| 1 Jax mouth seam (BLOCKER) | moustache, nose and cheek seam change on open shapes | **FIXED.** f135–137, f149–161, f333–336 and f348–349 keep the moustache, nostril line and cheek contour of the rest shape. I found no ghost moustache and no vertical line, even at 6x contrast. A new, smaller problem replaces it: see N3. |
| 2 Jax chin tuft vanishes | — | **FIXED.** The tuft stays on every open shape and slides down with the jaw. See N3 for the skin between lip and tuft. |
| 3 Jax smudged brow (BLOCKER) | — | **FIXED.** The 'wider' eyes (f329–354) have crisp brows on both sides (checked at 3x on f340). |
| 4 Mira floating tap hand (BLOCKER) | — | **PARTLY FIXED, now NOTICEABLE.** The smear is gone, and there is now an in-between with forearm and cuff (f68–69, f73–81). The first drawing (f66–67, f70–72, f82–83) is still a hand cut off at the wrist by her shoulder, about 10–15% smaller than the tap drawing. The hand appears from nothing at f66 and vanishes in one frame at f84. Evidence p2-03. |
| 5 Jax eyes snap | — | **MOSTLY FIXED.** The half-way states exist (f354 → f356 → f358). The brows still drop in one frame at f356. MINOR. |
| 6, 7 Jax blink half-states look the wrong way | — | **FIXED BY REMOVAL.** Neither Jax shot has a blink. Fine for these lines. |
| 8 Mira down-glance overlaps speech | — | **FIXED.** The glance (f10–25) has half-lid in-betweens and finishes before her first mouth shape (f34). |
| 9 Form snaps up | — | **PARTLY FIXED, NOTICEABLE.** There are now 6 drawings, but at f10–13 the paper rises with no hand holding it, and between f13 and f14 it rotates about 40° in one step. Evidence p2-04. |
| 10 Jax hands pop up; subtitle across palms | — | **Subtitle FIXED** (the hands no longer cross the text). **The entry is still quick:** nothing at f105–108, a low drawing at f109–110, the full plea at f111. MINOR. |
| 11 Jax plea hands frozen | — | **CHANGED, NOTICEABLE.** A second plea drawing was added, but it plays with no in-between: at f193 (and back at about f206) the left hand jumps about 60 px and rotates in one frame. This is the "mild boil" the builder reported, and it reads as a jump rather than a boil. Evidence p2-07. |
| 12 Mira stare, cut on a blink | — | **FIXED.** She blinks at the phrase gap (f280–284) and again at f303–307, 15 frames before the cut. |
| 13 Mira's big dark open shape on a soft line | — | **MINOR, unchanged.** The wide cell is still used (f262–279, f290–295). The lips stay consistent, so it now reads as speech. The L/tongue cell at f259–261 and f288–289 fills the mouth with tongue: fine at speed. |
| 14 Mira's closed cell steps sideways | — | **FIXED.** Her rest lips are used for closures (f271–273, f280–283, f299–303), with no sideways step. |
| 15 No F/V shape | — | **NOT FIXED** (the builder says so). On "very" (shot 2) there is no lower-lip tuck. MINOR. |
| 16 Baron's finger frozen | — | **NOT FIXED, and now abrupt (BLOCKER).** The "wag" drawing (f421–427) cannot be told apart from the hold drawing at full size. The "low" drawing (f441–443) drops the hand about 230 px and shifts it sideways in one frame, then it jumps back at f444. Otherwise the finger is the same drawing from f400 to f467. Evidence p2-01. |
| 17 Baron's hand pops in | — | **NOT FIXED, NOTICEABLE.** Nothing at f393, then at f394 the hand is already at shoulder height pointing sideways. The exit mirrors it: the hand is at the shoulder at f473 and gone at f474. The arc between the drawings (pointing sideways, diagonal, up) is good. Evidence p2-02. |
| 18 Baron's gritted grin | — | **FIXED, but replaced by N4:** no more teeth grin; the mouth is now mostly hidden. |
| 19 Baron's tongue in the L cell | — | **FIXED** (the L cell is no longer used). |
| 20 Baron's blink changes the design | — | **MOSTLY FIXED.** The blink now starts from his normal smiling eyes, same design. It is lopsided: at f419–421 and f471–473 the near eye shuts while the far eye stays half-open, so it reads as a wink (the builder says so). Evidence p2-08. NOTICEABLE. |
| 21 Baron's manic wide eyes; glove colour | — | **FIXED.** Smiling variant-B eyes throughout; the glove is white/grey, matching the proof. |
| 22 Head motion and cuts | — | **Still clean.** No jitter, and the cuts at f101, f240, f322 and f384 land on held poses. |

## New defects introduced by the fixes

| # | Shot | Frames (time) | What | Severity | Suggested fix |
|---|---|---|---|---|---|
| N1 | 5 | 441–444 (18.4 s) | The Baron's "low" accent is a single drawing about 230 px lower, cut in and out with no in-between. This is the most abrupt moment in the clip. Evidence p2-01. | BLOCKER | Add 2 drawings each way (on twos), or replace it with a small in-place wag of the finger and wrist. Make the "wag" drawing visibly different. |
| N2 | 5 | 411–413 (17.1 s) | Paste artefact on the Baron's open mouth: a dark navy patch spills outside the lip line on the right, under the moustache. Evidence p2-06 (left). | NOTICEABLE | Clip the mouth interior to the lip contour in that cell. |
| N3 | 2, 4 | 135–137, 149–161, 333–336, 348–349 | On Jax's widest shapes, the area between the lower lip and the chin tuft is smooth, slightly lighter skin with no stubble. The stubble pattern changes with each open shape. You do not see it at speed, but you do in a paused frame. The builder describes it as "darker"; I measured it as lighter and smoother. Evidence p2-05. | MINOR | Paint stubble texture into the open cells under the lip, or put the base stubble back over the patch the way the tuft now is. |
| N4 | 5 | 402–471 (16.75–19.6 s) | The Baron's mouth is hidden under his moustache for most of the line. I count it visibly open for about 25 of the 70 speaking frames (f408, f411–413, f420, f425–437, f453–456). The rest of the time the face does not move while the subtitle runs, so he can look as if he is not the one talking (the builder says so). | NOTICEABLE | Let the moustache lift slightly on open shapes (a 2–3 px moustache layer move), and make the chin and jaw drop visible below the moustache. |
| N5 | 2 | 193, ~206 | The plea→plea2 hand jump (row 11). | NOTICEABLE | One in-between each way. |
| N6 | 1 | 59–61, 61 | Very faint ghost of the original upper-lid line at the inner corner of the near eye in Mira's blink cells (only visible with contrast boosted). | MINOR | None needed now. |

## Per-shot verdicts (pass 2)

1. **Mira, dry line:** her face is good: lips consistent, the glance before the line now
   reads well, and the blink is clean. The hands are still the weak part: the paper floats
   up without a hand for a moment, and the pointing hand appears from behind her shoulder
   and disappears without leaving.
2. **Jax, fast sell:** the face now holds together: no more moustache jump or seam, and it
   reads as one person talking. The open-palm plea reads. The second plea pose snaps in
   rather than moving.
3. **Mira, soft line:** ready. It reads as a talking character with natural blinks.
4. **Jax, caught out:** ready apart from the small brow drop on the look-away. The eyes
   widening, then sliding away, sells the beat.
5. **Baron:** the face is on-model now and the eyes twinkle. He barely seems to talk under
   the moustache, his blink looks like a wink, and the finger is a statue that suddenly
   drops for a moment. This is where the owner will say "abrupt".

## Top five remaining (what the owner would most likely flag)

1. The Baron's finger: frozen, then a one-frame drop and pop back (f441–444).
2. The Baron's hand popping in and out at full height (f394, f474).
3. The Baron barely seems to talk under the moustache, with a dark smear at the mouth edge
   (f411–413).
4. Mira's hands: the paper rising with no hand (f10–13) and the tapping hand appearing and
   vanishing (f66, f84).
5. Jax's second plea pose jumps in and out (f193, ~f206).

## Overall (pass 2)

1 BLOCKER (N1), 9 NOTICEABLE (rows 4, 9, 11/N5, 16, 17, 20; N2, N4), several MINOR.
All three pass-1 blockers are verified: two are fixed outright (Jax mouth seam, Jax brow), and
the third (Mira's floating hand) is improved to NOTICEABLE. Faces and lips (the owner's first
concern) are now in good shape for Mira and Jax.

**Verdict: NOT READY.** The Baron's shot is the problem: one obviously abrupt drop, pops in
and out, and a mouth that barely moves. Fix N1, the Baron's hand in/out (add one drawing
each way) and N2. Once that is done, this can go to the owner as **SHOW WITH NAMED CAVEATS**:
the Baron's mouth is hidden by his moustache, there is no F/V shape, and Mira's hand
entrance is still fast. Shots 3 and 4 could be shown today.

Not checked: audio (lip-sync was judged only from the order of mouth shapes); other displays;
anything outside this clip.

---

# Check 3 (face stability) — rebuilt talking faces, 29 Nov

The owner said Mira's face moves sideways, with the top and bottom halves behaving
differently, and that Jax is better but could improve. The builder rebuilt the talking faces
so that the jaw is the base drawing moved straight down, and only the lips, teeth and tongue
come from the chart.

Clips checked:
- `E01-sample6-facetest-720p.mp4`: 516 frames, every one exported.
- `E01-sample6-facetest-stabilised-720p.mp4`: 212 frames, every one exported. The left half
  is a head-locked, enlarged canvas; the right half is the final picture.

Canvas segments, matched to the final clip by image matching:

| Line | Canvas frames | Final frames |
|---|---|---|
| Mira line 1 | 0–27 | 29–56 |
| Jax line 2 | 28–133 | 109–214 |
| Mira line 3 | 134–186 | 248–300 |
| Jax line 4 | 187–211 | 328–352 |

Converting canvas pixels to pixels at 1080p uses the measured scale for each shot: Mira ×0.743,
Jax shot 2 ×0.585, Jax shot 4 ×0.773. **I did not hear the audio.** I used my own measurements
throughout, not the builder's `measure.json`.

## Numbers (my own measurements)

**A. Head-locked canvas: the face below the nose measured against the nose.** I used template
tracking for the nose and chin, and a lip-colour mask for the lip corners.

| | Nose drift | Chin x vs nose | Lip-corner midpoint vs nose | Jaw drop (straight down) |
|---|---|---|---|---|
| Mira, line 1 | 0 | within ±1.1 px | 5.2 px spread (canvas 315→322) | up to 18.6 px |
| Mira, line 3 | 0 | within ±0.8 px | 5.2 px spread | up to 18.6 px |
| Jax, line 2 | 0 | within ±0.5 px | 2.9 px spread | up to 7.5 px |
| Jax, line 4 | 0 | within ±0.7 px | 3.9 px spread | up to 7.7 px |

All values are at 1080p.

- **The chin and jaw are now locked to the nose.** There is no sideways swim of the lower face
  on either character. This is the defect the owner described, and it is fixed.
- **Mira's mouth centre: the builder's claim of about ±1.3 px is not what I measure.** Within
  her speech shapes the corner midpoint stays inside 1.9 px. But her resting smile (the base
  drawing's closed lips) sits about 5 px to the right of her speech shapes, and is tilted more
  (5.4° against 2.6–3.7°). So every time she goes from rest to talking, or back, the mouth
  steps about 5 px sideways, and the lip style changes at the same moment (see M2). This
  happens 8 times in her two lines. It is the most likely remaining cause of "the bottom half
  is shifting". Evidence p3-05.
- **Jax's mouth centre** is within 3–4 px and changes smoothly between shapes.

**B. Final clip, with head motion.** I tracked the upper face (eyes and nose) as the head with
a rigid fit, and the jaw block below the mouth separately. The figure is how far the jaw sits
from where the head says it should be, horizontally, at 1080p:

| Shot | Range | Largest change in one frame | Head motion in the shot |
|---|---|---|---|
| Mira, shot 1 | −3.0 to −0.8 px | 0.66 px | ±1° turn, 15 px travel |
| Mira, shot 3 | −2.6 to 0.0 px | 0.45 px | ±1.8° turn, 17 px travel |
| Jax, shot 2 | +0.25 to +2.3 px | 0.17 px | ±0.4° turn |
| Jax, shot 4 | within ±0.7 px | 0.54 px | ±1.7° turn |

For Jax shot 4, the rigid fit jumps when his eye drawing changes, so I measured nose against
chin directly. The value reaches −2.9 px only at f334–338, where the open mouth gets into the
chin template.

**The lower face rides with the head.** It does not lag, swim or slide. The only drift is a
slow 2–3 px over several seconds, which is not visible. Blink frames were measured separately
(next section).

**C. The top half: eyes and brows against the head.** When Mira blinks, her brows move.
- On the head-locked canvas, frames 165→170 (final f279–284), the brow centre goes
  +10, +6, −4, +6, +10, 0 canvas px sideways and 0, +5, +3, −2, +3, +5 vertically. That is a
  zigzag of up to about **±7 px sideways and 4 px vertically at 1080p**.
- The blink drawings also have slightly different brow shapes (the area of the brow drawing
  changes by up to 9%).
- The same happens in all three of her blinks: final f59–63, f280–284 and f303–307.
- This is very likely the owner's "top half is moving different". Evidence p3-04.
- Outside blinks the eyes and brows are locked (0 px). Jax has no blinks in these shots.

## Defects found

| # | Who | Frames | What | Severity | Fix |
|---|---|---|---|---|---|
| J1 | Jax | Every wide or open shape; very clear in the close-up, final f333–336, f341–343 and f348–349 | **A hard-edged rectangular skin patch to the right of the mouth.** It is flat, stubble-free and lighter, with straight vertical and horizontal edges and a second copy of the cyan rim line inside it. It flashes on with every open shape and off at rest. Evidence p3-01. | BLOCKER (close-up) / NOTICEABLE (medium shot 2) | Clip the jaw-move region to the face outline, keep the rim line outside it, and carry the stubble texture across instead of a flat fill. |
| J2 | Jax | Canvas 37, 92–93, 123–126 = final 118, 173–174, 204–207 | **The lower lip disappears.** Upper teeth or upper lip sit over bare, smooth skin, and the chin tuft floats lower and blotchy, about 10 px under where it should be. Evidence p3-02. | NOTICEABLE | Those cells (the near-closed and pressed shapes) need the lower lip drawn, and the tuft offset taken from the actual jaw drop of that cell. |
| J3 | Jax | Final 133, 148, 170, 198 (shot 2) and 332, 339 (shot 4) | **The "teeth block" cell.** Over-large square teeth, and the lower lip is cut away at the left corner. It reads as a grimace or a denture, not speech. Evidence p3-03. | NOTICEABLE | Redraw the cell with normal-size teeth and an intact lip corner, or use the EH cell in its place. |
| M1 | Mira | Final 59–63, 280–284, 303–307 | Brows slide and change shape during blinks (about ±7 px). Evidence p3-04. | NOTICEABLE (the owner's "top half") | Blink cells must reuse the base brows unchanged; animate only the lids. |
| M2 | Mira | Every rest↔speech change (8 times) | The resting smile sits about 5 px right of the speech shapes and is drawn differently: lighter pink, a thin outline only on the upper lip, upturned dotted corners. The speech shapes are darker red with a heavy outline. The lips change style and position together. Evidence p3-05. | NOTICEABLE | Use a chart "rest" cell drawn in the speech-lip style and registered on the same centre, instead of the base drawing's lips. Or recolour and re-register the base lips to match. |
| M3 | Mira | Final 39–42, 45, 49–50, 262–263, 266–270, 275–279, 290–294 | A stray short dark dash on her left jaw appears on open shapes only, so it flickers on and off. Evidence p3-06. | MINOR | Clean that stroke out of the jaw-move layer. |
| M4 | Mira | Final 43–44 (canvas 14–15) and similar thin "teeth" shapes | A faint chin-crease shadow under the lower lip (the builder reported it). It is soft and small. Evidence p3-06. | MINOR | Lighten it or remove it. |
| M5 | Mira | Final 280–282 | A faint ghost of the open-eye lid crease above the closed lid in the blink cells (also seen in pass 2). | MINOR | — |

## Changed arms (checked once)

- **Mira's paper arm (f10–29):** the paper and then the hand slide up from the bottom edge of
  the frame on a continuous path, and the hand matches her skin and size. No pop and no
  detached piece. Fixed compared with pass 2 (no more floating paper or 40° snap).
- **The Baron's arm, in (f394–409) and out (f470–485):** it slides up from, and back down
  past, the bottom of the frame at 20–27 px per frame. The glove's size is constant while fully
  in frame (16.3–17.5 k pixels of glove, under 7% variation). The old one-frame 230 px drop is
  gone: during the hold (f410–469) the finger does small in-place wags and tilts, with the
  largest step 17 px, which reads as gesture. **N1 from pass 2 is fixed; row 17 (pops in and
  out) is fixed.**
- Not re-checked here: the Baron's face, which the builder says is unchanged, so the pass-2
  issues still stand (mouth barely visible, wink-like blink, dark spill at f411–413 in the
  pass-2 build). Also not re-checked: Jax's second plea step, which the builder says is not
  fixed.

## Per-character verdict

- **Mira: MOSTLY HOLDS.** The chin and jaw are locked to the head (within ±1 px), and the lower
  face rides with the head with no swimming. It does not hold in two places:
  1. Her brows slide during each of her 3 blinks.
  2. Her mouth steps about 5 px sideways and changes lip style every time it goes between
     rest and talking.

  Both are short, repeated events of the kind the owner noticed.
- **Jax: MOSTLY HOLDS geometrically.** The chin is within ±0.7 px, the mouth centre within
  3–4 px, and the lower face rides with the head. But on the close-up the face does not read
  as one solid surface: a rectangular skin patch flashes beside his mouth on every open shape.
  Add to that the lip-less frames with a floating tuft, and the block-teeth cell.

## What a critical owner would still complain about (in order)

1. Jax, close-up: "there's a box next to his mouth": the flat, hard-edged patch flashing with
   every open shape (J1).
2. Mira: "her eyebrows jump when she blinks" (M1).
3. Mira: "her lips change when she stops talking": the resting smile is a different colour
   and outline and sits about 5 px to one side (M2).
4. Jax: "his lower lip disappears" and "the teeth look fake" (J2, J3).
5. Small things he may catch on a second look: the dash on Mira's jaw (M3) and the chin
   crease (M4).

## Overall verdict (check 3)

**NOT READY.** One blocker remains: Jax's hard patch in the close-up (J1). It is a mask fix and
should be cheap. With J1 fixed, this becomes **SHOW WITH NAMED CAVEATS**:
- Mira's brows move during blinks.
- Mira's resting lips differ from her speaking lips.
- Jax has a few lip-less and block-teeth frames.
- The Baron's face is unchanged from pass 2.

The main complaint, the lower face sliding against the upper face, is fixed for both
characters by measurement.

Evidence images (this check replaces the earlier ones) are in `samples/e01/sample6-facetest-QA/`,
`p3-01` to `p3-06`.
