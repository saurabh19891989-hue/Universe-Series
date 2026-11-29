# E01 sample 7: independent frame-level QA

## Pass 4 (29 Nov, render 11:17)

**Verdict: READY WITH NAMED CAVEATS.** All six fixes I checked are confirmed. I found no new
fault from them, and nothing that passed earlier has regressed.

**Caveats to pass to the owner, in plain words:**
1. **Nobody has listened to it.** The sound and how well the mouths match the words have not
   been checked by anyone who can hear.
2. **In the over-the-shoulder shot, Jax's back hardly moves while he is talking**
   (13.2–14.9 s). It is the back of the speaker, but it is nearly still.
3. **The stamp at the very start is small in the wide shot.** It now lands and holds, but you
   have to be looking for it.
4. **The mouths jump between fixed shapes rather than flowing.** They are clean and in place,
   but this is drawn-cartoon style, not smooth 3D-style lip motion.
5. **In the last shot Mira does not speak and her lips do not move.** Her "almost smile" is in
   her eyes only.

**Method:**
- Every frame was exported again.
- I made every-frame strips of:
  - Jax's eyes in S2b, S4, S6 and S8;
  - the walk arm over f96–135;
  - Mira's fingertip over f481–497;
  - the stamp over f8–26;
  - the over-shoulder shot over f300–365.
- I measured frame-to-frame shifts of the face, body and background in every shot, looking
  for one-frame jumps.
- Regression sweep: mouth strips for S5 and S6, blink strips for S5 and S9, and a re-run of
  cut detection.
- **No audio.**

### The six fixes plus the back motion, checked

| # | Claim | Result |
|---|---|---|
| 1 | Jax's double iris | **FIXED.** One iris per eye at f424–434, f527–531 and f702–730. The larger mask clips no brow and leaves no skin patch or lid edge. I also stepped through S2b (f144–273), including both blinks (f203–209, f245–251): clean drawn steps, brows intact. A faint diagonal lid-crease line shows on the half-lid cell; it reads as a crease. Evidence p4-01. |
| 2 | Walk arm shards | **FIXED.** No loose pieces through f96–135 (a full cycle both ways). A thin dark armhole line shows at the near shoulder on the forward swing; at full size it reads as a jacket seam. **Acceptable at speed.** Evidence p4-02. |
| 3 | Paper patch on Mira's fingertip | **FIXED.** No extra paper pixels on either tap (0 px at f481–487 and f492–497, against about 1,900 px before). The fingertip, nail and outline are intact. Evidence p4-03. |
| 4 | Jump at f321 | **FIXED.** The background and Mira move a steady +0.1 to +0.2 px a frame through f316–325. |
| 5 | Jump at f643 | **FIXED.** Jax's face and body move a steady +0.2 to +0.3 px a frame through f638–647. |
| 6 | Stamp rebuilt | **Reads now, at full size.** The stamp comes down in f12–13 (1–2 smear frames), sits on the stack and holds over f14–20, then lifts (f21–26). The hard cuts where her arm meets the sill and tray: the stamp's base is cut flat at the sill line while it is down. Too small to see at speed in the wide shot. Evidence p4-04. |
| 7 | Jax's back moves on his line (f316–357) | **Not visible.** I measured his head and shoulders moving under 1 px over the whole line. It is caveat 2. Evidence p4-05. |

### Regression sweep

- **Cuts:** the same 9, at 3.42, 6.0, 11.42, 16.21, 18.13, 21.92, 27.21, 29.21 and 31.5 s.
- **One-frame jumps:** I swept every shot and found none, apart from the cut into the first
  shot from black. One flagged frame in S7, f666, is the mouth changing shape, not a movement.
- **Blinks:** still drawn steps (Mira f503–512 and f771–780; Jax f203–209 and f245–251).
- **Mouths:** still hard cuts and in register (Mira f444–502, Jax f550–590). Jax's mouth patch
  stays clean.
- **Hands:** Jax's plea and Mira's form and tap are unchanged from pass 3, which was smooth.

### "Not smooth" moments that remain (all small)

1. Jax's still back while he speaks in the over-shoulder shot.
2. The mouths stepping between shapes, most noticeable on Jax's wide open shapes (S6 f569–580).
3. The quick 1–2 frame smears on the stamp down-stroke and on the finger lift-off.

### Not checked

- Audio and lip-sync to sound.
- Collar, hood, strap and braid lag, and earring swing (not measured).
- Colour on other displays.

---


## Pass 3 (29 Nov, earlier render)

**Verdict: NOT READY.** It is close. Two faults are left in the places the owner looks first
(eyes, then hands), plus two one-frame jolts. All of them look small to fix. After they are
fixed it should be **READY WITH NAMED CAVEATS**.

**Clip:** `scratchpad/s7/E01-sample7.mp4`, rendered 10:42, 900 frames. The cuts are unchanged:
f82, 144, 274, 389, 435, 526, 653, 701, 756.

**How I checked:**
- Every frame was exported again.
- I made every-frame strips of eyes and mouths for every speaking shot, every-frame strips of
  hands and arms for the walk, form, tap, plea and stamp, and the whole over-shoulder shot
  (S3) frame by frame.
- I looked at single frames at 2–3x wherever a strip changed.
- Measurements:
  - per-frame difference in the eye and mouth areas for every shot;
  - mouth corner and edge positions against the nose, for Mira's in-between cells;
  - frame-to-frame shifts of the face, body and background across every shot, to find
    one-frame jumps;
  - the size and frames of the fingertip patch.
- **No audio.**

### Blockers

| # | Frames | What | Fix |
|---|---|---|---|
| P3-B1 | Jax: S4 f424–434, S6 f527–531, **S8 f704–729** (held about 1 s in close-up during the lean), and the half-lid frames of f703 and f728 | **Jax's half-lid, looking-down eye drawing has two irises per eye**, one above the lid line and one below it. This is not a blend: it is the cell itself, or a lid layer drawn over the open eye without masking it. In the lean it is the main expression of the shot, and at full size it reads as a "double eye". Evidence p3-01, p3-02. | Redraw or mask the half-lid cell so only the lower iris shows: cut the open-eye layer at the lid line. Check Jax's other lid states for the same thing (I saw it only in this cell). |
| P3-B2 | Walk f99–104 and f124–133 (every forward swing of the near arm) | **Loose pieces at the shoulder and elbow.** Torn bits of jacket, a pale chip and a stray finger-like piece hang off the torso behind the swinging arm. They look like leftovers of the original painted arm that were not cut out of the body layer. The new elbow joint itself bends cleanly. Evidence p3-03. | Clean the arm area out of the torso layer (paint the jacket side and hem under the arm), so only the arm piece carries the arm. |

### Should fix

| # | Frames | What | Fix |
|---|---|---|---|
| P3-F1 | Mira S5 **f483–487 and f492–497** (each finger lift) | **Confirmed: a paper-coloured patch rides with the fingertip** past the page's right edge, over the background. It peaks at about 80 × 55 px at 1080p (f485, f494), about 1,900 px². It is visible on both taps, 10 frames in all. Evidence p3-04. | Clip the form's under-layer to the page outline, or take the paper fill out of the arm piece's alpha. |
| P3-F2 | OTS **f320→321** (the "spike at f321") | The background and Mira jump **+6 px sideways in one frame** while Jax's back stays still. Before f321 the background drifts −0.4 px a frame; after it, it holds still. This is a camera-move restart, and it reads as a jolt in a still shot. Evidence p3-05. | Make the camera drift continuous across f321 (ease it, or keep the same drift). |
| P3-F3 | S6 **f642→643** (the "spike at f643") | Not the hands: they have left by f642. **Jax's whole body and head jump +5 px sideways in one frame** against a still background, then carry on drifting at +0.3 px a frame. It looks like a reset of the body-sway offset after the gesture ends. Evidence p3-06. | Blend the sway offset back over 6–8 frames when the gesture ends. |
| P3-F4 | Wide S1 f11–14 | **The stamp does not read.** The hand and stamp drop below the desk line in 2 smeared frames and are gone. No hit lands on paper, and the desk and lamp shake from f15 is too small to notice at this size. The page beat (f26–50) **does** read: hand visible, page turns and lowers. Evidence p3-07. | Keep the stamp in sight at the bottom of its drop for 2–3 frames (stamp on the page, a small squash), then lift. |

### Minor

- **S9 (f756–899) has no lines and the mouth never changes**, so the "almost smile" at f778 is
  carried by the eyes only. Fine if intended, but the owner may expect the lips to move.
- **Gaze overshoot:** I did not measure the 3.5 px overshoot. In the strips the gaze changes
  look settled, with no snap.
- **OTS: Jax's back barely moves during his own line** (f316–357). It is near-still (under
  1.5 px a frame), so the back of the speaker is rigid.

### The builder's claims, checked

| Claim | Status |
|---|---|
| B1/B2: blinks are drawn steps, one drawing per frame | **FIXED** for every blink I checked: Mira f27–30, f278–282, f303–306, f360–364, f505–510, f773–778, f840–844, f866–868; Jax's open↔half-lid changes f527–531 and f703–706. There are no cross-fades. The one remaining eye fault is the half-lid cell itself (P3-B1). |
| B3: mouths are hard cuts; new in-between cells | **FIXED and in register.** There are no blended frames in any speaking shot: Mira S1, S3, S5, S7 and Jax S2b, S4, S6, S8. On Mira (S5, S7) the in-between cells stay in place against the nose: mouth corners within about 5 px, the upper-lip top within the drawn opening, no sideways jumps, no size jumps. Teeth stay under the upper lip. Jax's in-between cells look in register in S2b, S4, S6 and S8 (checked by eye frame by frame). |
| Jax's mouth patch is now a soft oval | **FIXED.** There is no square edge in f399–403, f553–583 or f720–735, and the stubble stays continuous around the mouth. Evidence p3-08. |
| Walk arms are now upper arm plus forearm | The elbow bends cleanly, and the shoulder overlap hides the pivot. **But loose shards remain** (P3-B2). The walk reads as a walk: head bob, arms swinging opposite, background slide steady. |
| Wide shot: stamp at 0.58 s, page beat | The page beat reads; **the stamp does not** (P3-F4). |
| Hands: Jax's plea in and out over 23 frames; Mira's form rises over 20 frames, lowered at 21.1–21.85 s | **FIXED.** Jax's hands come in over f538–560 and leave over f626–642 with no pop. Mira's form rises over f436–447 and lowers over f512–524 before the cut. Smear now lasts only 1–2 frames at peak speed. |
| Lagging collar, hood, strap, braid | No defect seen in the strips; not measured. |
| f321 and f643 spikes | Both are real one-frame jumps (P3-F2, P3-F3). |
| The coordinator's fingertip patch | Confirmed and sized (P3-F1). |

### Top five "not smooth" moments at speed (most visible first)

1. Jax's doubled eyes during the lean, S8 f704–729 (and briefly in S4 and S6).
2. Loose shards flapping behind the swinging arm in the walk.
3. Jax's body jolting 5 px at f643, and the background and Mira jolting 6 px in the
   over-shoulder shot at f321.
4. The paper patch stuck to Mira's fingertip on each tap.
5. The stamp vanishing below the desk in the opening wide shot, so the opening beat has no
   hit.

### Not checked

- Audio, and real sync to the sound.
- Collar, hood, strap and braid lag; earring swing; gaze overshoot (none measured).
- Colour on other displays.
- Jax's mouth cells measured by numbers: I checked them by eye only, because the stubble
  defeats my lip mask.

---

## Pass 2 (earlier render)

**Clip:** `scratchpad/s7/E01-sample7.mp4`, 1920x1080, 24 fps, 900 frames, 37.5 s.

**Reviewer:** an independent QA critic who did not build this sample. Date: 29 Nov.

**How I checked:**
- Every frame was exported and looked at as crops at full size or larger: per-shot strips at
  every frame for faces and hands, and 2–3 frame steps for the wide views.
- Measurements:
  - frame-to-frame picture difference across the whole clip;
  - for Jax shots 2b and 6 and Mira shots 5 and 7: head-locked tracks, where the eyes and nose
    are fitted rigidly and the jaw/chin and brows are measured against them;
  - in the walk: the background pan speed, measured on three areas, and the body's position
    and bob.
- **I did not hear the audio.** Lip-sync was judged from the subtitle text and the line times
  in the shot list only.

**Cuts found:** f82, 144, 274, 389, 435, 526, 653, 701, 756. These match the shot list: 9 cuts,
10 shots.

## Blockers (the owner looks at these first)

| # | Frames | What is wrong | Fix |
|---|---|---|---|
| B1 | Mira S5 f505–510; S9 f773–778 and f840–842; S1 about f27–30 | **Blinks and eye-state changes are cross-fades between two eye drawings, not drawn in-betweens.** In the middle frames the open iris and eyeliner show through a see-through closed lid: two eyes on top of each other, with grey and brown smears. At speed this reads as a shimmer or "melting" eye rather than a blink. It happens in every blink and in the half-lid "almost smile" change at f840. Evidence 01 (pass-2 image, since replaced). | Hard-cut the eye drawings: open → half → closed → half → open, each held 1–2 frames, with no opacity blend. If a drawing is missing, hold the nearest one; never blend. |
| B2 | Jax S8 f703–705 and f727–729 (also check S2b/S4/S6) | The same cross-fade on Jax's eyes during the lean. Grey, see-through irises appear at f705 and f729, and the near eye looks doubled. Evidence 02 (pass-2 image, since replaced). | As B1. |
| B3 | Mira S5 f474–476 and f497–499; S3 about f376 | **Mouth changes are blended, not cut.** In the middle frames two mouth shapes overlap: a ghost second lower lip and teeth showing through lips. This contradicts the builder's note that "mouths show chart shapes only, held 2 frames". It is the owner's number-one area ("mouth needs the most work"). Evidence 03 (pass-2 image, since replaced). | Remove the blend on mouth changes. Cut straight from chart shape to chart shape. If a softer change is wanted, add drawn in-between cells instead. |

## Should fix

| # | Frames | What | Fix |
|---|---|---|---|
| F1 | Jax S4 f399–403, S6 f553–556 and f568–580, S8 f720–722 (every open mouth) | **A square paste patch to the right of Jax's mouth.** On open shapes a rectangle of flatter skin appears beside the mouth corner, with a straight vertical edge where the stubble stops. It is the same fault as the earlier face test (row J1 there). Very visible in close-ups. Evidence 04 (pass-2 image, since replaced). | Feather the mouth patch to the face outline, and carry the stubble texture into it, or limit the patch to the lips. |
| F2 | Walk f99–106 (each back-swing) | **Jax's back arm detaches at the shoulder.** The rigid arm piece leaves a gap at the armpit, showing the wall behind, plus a loose orange shard. Evidence 05 (pass-2 image, since replaced). | Pivot the arm piece under a shoulder overlap (jacket drawn over the joint), or reduce the swing angle. |
| F3 | S1 f12–50 (wide) | **The lifted paper floats.** A small sheet rises and wobbles beside the tray with no hand or arm holding it; Mira's hands are hidden behind the desk. The "stamp" beat is not visible either. Evidence 06 (pass-2 image, since replaced). | Show her hand and forearm holding the sheet, or cut the prop move from the wide shot. |
| F4 | Jax S6 f545–548 in, f634–638 out | Both hands arrive and leave in about 4 frames as heavy smears (admitted by the builder). It reads as a pop. Evidence 07 (pass-2 image, since replaced). | Take 8–10 frames with an ease-out; keep the smear to 1 frame. |
| F5 | Mira S5 f446–456 (form rises), f472–478 (finger in), f506–512 (finger out) | The form and the pointing hand are strong motion-blur smears while they move. The pointing hand at f474 is unreadable. Acceptable for one frame, but here it lasts 3–5 frames. Evidence 08 (pass-2 image, since replaced). | Use less blur (shorter shutter), or slow the moves by a few frames. |
| F6 | Jax S8 f701–733 then f734 | The confidential down-and-sideways look switches to the up-look in a single cross-fade at f727–729 (B2). Together with the ghosting it is the most noticeable eye moment in Jax's shots. | Drawn gaze in-between, and no blend. |
| F7 | Jax S8 f720–722 | Tongue pushed out over the lower teeth on "…is so ex-clusive". At full size it reads as licking his lips. | Use the L shape with the tongue behind the teeth, or a plain open shape. |

## Minor

- **Continuity S5 → S7 (f525 → f653).** Same framing on Mira, but in S5 she holds the form at
  left of frame and in S7 the form and her hands are gone. Reads as a jump if noticed.
- **S6 f550–633, left hand.** A strap piece behind the fingers ends with a straight cut at the
  fingertips.
- **Walk framing.** The framing is knee-up, but the legs are barely visible (the frame bottom
  is at mid-thigh). The walk reads from the head bob (about 9 px, steady rhythm) and the arm
  swing, not from the legs.
  - The background pans at a constant 14 px per frame on the near wall and 8 px on the far
    wall, with parallax; there are no stutters.
  - The body is locked in frame (±4 px).
  - It reads as a tracking walk, a little "floaty".
- **Composite.** Moon-window key edges are clean in S1, S2b, S6 and S9 (checked at full size).
  The fade (f885–899) is smooth.

## Measured, no defect found

- **The lower face does not slide against the head.** On the head-locked tracks Jax's jaw is
  within ±5 px sideways at 1080p (S2b, S6). The only jumps above 4 px come on open-mouth
  frames, where the opening itself disturbs the tracker. Mira's jaw is within ±3 px (S5, S7).
  Brows stay put (within 2 px) outside blinks.
  - In S6 the chin's resting height drifts about 19 px over the shot. That matches the body
    rising into the plea pose and the head pitching, not a sliding jaw; I could not see it as
    a slide in the strips.
  - This "top/bottom half" complaint looks fixed.
- **Frame-to-frame difference across all 900 frames:** no frozen frames and no single-frame
  pops, apart from Jax's hands (f547–548, F4).
- **Cuts.** Screen direction is consistent: Jax walks and looks screen-right and Mira looks
  screen-left throughout. Each cut lands with the mouth closed or between lines, and no line
  is cut mid-word in the shot timing. The OTS shot (S3) holds Jax's back and hair still while
  Mira talks.
- **Hands.** Finger counts are correct wherever a hand is clear: Jax's plea hands have 5
  fingers each, Mira's form hand and pointing hand have 5. Skin tones match the faces.
  Mira's arm joins at a cuff and sleeve.

## Top five a viewer would call "not smooth" (most visible first)

1. Blinks and eye changes that dissolve into double, see-through eyes (B1, B2), on both
   characters, about 8 times.
2. Mouths that blend two shapes, so lips and teeth ghost (B3).
3. Jax's square skin patch flashing beside the mouth whenever it opens wide (F1).
4. Jax's hands snapping in and out in 4 smeared frames, and Mira's form and finger moving as
   smears (F4, F5).
5. The walk's back arm coming loose at the shoulder (F2), and the floating paper in the
   opening wide shot (F3), which is the first thing on screen.

## Verdict

**NOT READY** to put in front of the owner as the go/no-go sample. B1–B3 are exactly the eyes
and mouth he named, and they are render-setting faults (opacity blends) rather than drawing
problems, so they should be quick to remove. Then fix F1–F3 and re-check.

## Not checked

- Audio, including the real sync of mouth shapes to the sound.
- Hair lag and earring swing: seen in the strips with no defect noticed, but not measured.
- Not every frame of S2b and S4 at full size: I checked mouths frame by frame and eyes in
  strips.
- Colour on other displays.
