# Production capacity — first estimate (29 Nov 2026)

Asked by the owner: once everything is decided, how many 24-minute episodes (each with 3–4
shorts) can the current setup produce? Setup: the Claude plan this session runs on, Codex
pictures on a ChatGPT Plus plan, one cloud machine (4 vCPU, 16 GB RAM, no GPU).

**Status of these numbers.** Measured on 20-second to 2:42 samples only. No full episode has
been produced, and the look is not yet approved. Anything marked "estimate" is extrapolated.

## What one 24-minute episode needs

| Resource | Per episode | How we know |
|---|---|---|
| Codex pictures | 500–700 (estimate) | Sample 5 used 55 pictures per finished minute before in-betweens; builder's steady-state guess was 300–400; finesse adds in-between drawings. First episodes need more (new cast, sets). |
| Render | 5–8 CPU-hours per full pass | Measured 13–21 CPU-seconds per second of video at 1080p |
| Voices | about 1 hour of machine time | Measured 2–4 s of compute per second of audio; ~15 min of dialogue, some retakes |
| Music and mix | minutes | Measured about 1 CPU-second per second |
| Script | about 1 hour of agent time | Measured: writer 26–35 min, critic 13–20 min, revision 8 min |
| Posing, checking, fixing | 40–60 agent-hours (estimate) | Sample 5 took 2.2 agent-hours for 2:42 at a quality the owner rejected; the face test needed 5 passes |
| Owner's review | about 1 hour | Watching 24 minutes plus shorts, notes |
| Shorts (3–4) | about 1 agent-hour, minutes of render | Cut and reframed from the finished episode |

## What the setup can supply

| Resource | Capacity | How we know |
|---|---|---|
| Codex pictures (Plus) | about 200 per 5-hour window, about 1,000 per week | Usage log: 180 pictures = 88% of a window; ~334 pictures = 32% of the week |
| Machine | 96 CPU-hours a day | 4 vCPU |
| Agent hours | several builders in parallel, limited by the Claude plan's usage allowance | The showrunner cannot read the usage meter; the owner can (Settings → Usage) |

## Result

- **Pictures are the tightest limit: about 1.5–2 episodes a week** on the Plus plan.
- The machine is not the limit: an episode needs roughly 6–8 hours of it (render passes, voices).
- Agent work is the second limit: 40–60 builder-hours per episode is 10–15 hours of clock time
  with four builders working side by side, and a large share of the Claude allowance. Unverified.
- **Realistic today: about 2 episodes a week, each with 3–4 shorts. Not an episode a day.**

## What would raise it

1. A higher picture allowance (ChatGPT Pro, or a second picture route). Limits not measured.
2. A growing library: every approved character rig, gesture and set is reused, so later episodes
   need fewer new pictures.
3. Posing presets (point, shrug, lean, walk) so builders key scenes faster.
4. A larger machine (16+ vCPU) once several builders render at the same time.

With all four, 4–5 episodes a week is plausible; one a day would need proof on a full episode.

## Revision after sample 7, second pass (29 Nov, later)

Sample 7 is the first scene built at the "finesse" level (arms moving on every frame, layered
hair and body, motion blur). It changes two rows above. Figures are from one 37.5-second scene.

| Resource | First estimate | Now | How we know |
|---|---|---|---|
| Render per full episode pass | 5–8 CPU-hours | about 62 CPU-hours, about 17 hours of clock time on 4 cores | Measured 155 CPU-seconds per second of video with motion blur (27 min for 37.5 s). The builder is asked to cut this by blurring only what moves fast; new figure pending. |
| Pictures per finished minute | 20–30 | 8 when the cast's face sets and the set already exist (measured: 5 pictures for 37.5 s); 80–120 for a minute with new poses and places (builder's estimate) | Sample 7 reused every face chart from the face test. |
| Posing and checking per finished minute | about 2 agent-hours | 3–4 agent-hours (builder's estimate; sample 7 has taken about 2 h for 37.5 s so far and is not finished) | |

What that does to the result:
- An episode is 24 minutes in 8–12 places with guests. If half its minutes need new poses or
  places, it needs roughly 1,000–1,500 pictures: one to one and a half weeks of the Plus allowance.
- Agent work becomes about 70–100 builder-hours per episode.
- The machine is no longer free: one full render pass is most of a day unless the blur cost comes down.
- **Honest figure at this finish level, today: about one episode a week, not two.** The first
  episodes will be slower (every character, set and gesture is new); later ones faster.
- Still unproven on anything longer than 2:42.

## Revision after sample 7, third pass (29 Nov, 11:00 UTC)

- **Render:** blur now only on what moves fast: 62.8 CPU-seconds per second of video (was 155).
  A full 24-minute pass is about 25 CPU-hours, about 6.5 hours of clock time on 4 cores.
- **Pictures:** 9 for the whole 37.5 s sample, about 15 per finished minute, with the cast's
  face charts and the set already made. New places, guests and poses come on top (estimate
  unchanged: 80–120 per minute where everything is new).
- **Builder time, measured:** three passes took about 25 min + 1 h 27 min + 47 min = about
  2 h 40 min for 37.5 s, plus two independent checks of about 10 min each and a 6-minute score
  and mix. Much of that was building tools that now exist. A steady-state figure needs a second
  scene built with the finished tools.
- **Result stands: about one episode a week at this finish level** on the Plus picture
  allowance and this machine, slower for the first episodes. Not proven beyond 2:42.
