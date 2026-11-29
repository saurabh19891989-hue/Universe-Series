# Universe Undelivered (channel: Legends Overheard) — project rules

**PROJECT PAUSED by the owner on 29 Nov 2026. Read `PAUSE-HANDOVER.md` first:** it says what was
tried, where we stopped, the technical setup, where everything is saved (all of it in this repo,
including `archive/pause-2026-11-29/`) and how to resume. Ask the owner what he wants
before restarting any production work.

Working title was "Secret Universe"; older files still use it.

Original YouTube fiction series. Real space footage is the set; the story, characters and
score are ours. Episodes run 22–26 minutes in two halves with a cliffhanger in the middle
(owner, 28 Nov; was 30–40); first test is Season 1 = 10 episodes.

## Start here
1. Read `STATUS.md` (where we are, what is waiting on the owner).
2. Read `canon/SERIES-BIBLE.md`, `canon/season-01.md`, `canon/WRITERS-RULEBOOK.md`,
   `canon/SCENE-PLAYBOOK.md`.
3. For an episode, read `episodes/ENN/WHERE-I-STOPPED.md` before doing anything.
4. Before making any picture, read `production/IMAGE-PIPELINE.md` and `canon/CHARACTER-LOCKS.md`.
State lives on disk, never only in a chat. Update `STATUS.md` when a milestone lands.

## Owner's standing preferences
- Replies short and plain: say what was checked and what was not.
- Fast-paced, never boring; balance of comedy, drama, romance, action. All references
  (Goodfellas, Guardians, British comedy, Zimmer, Ilaiyaraaja) are guidelines — improvise.
- Pictures: generated through the Codex CLI on the owner's ChatGPT subscription (a Plus plan,
  owner confirmed 28 Nov). Use it freely: if more pictures make the animation smoother, make
  more (owner, 28 Nov). Every recurring character, set and prop has one approved master image; new images
  always use it as a reference so faces never change. If a usage limit is hit: stop, note the
  reset time it shows, WAIT for that time and resume by yourself (owner, 27 Nov late) — do not
  ask the owner to reset it.
- Everything else free or in-house (voices Kokoro, composed music, own sound and editing). No paid
  subscriptions or per-episode API costs. Temporary credits may be used only as a one-time
  booster, never as something the pipeline depends on.
- Look (owner, 28 Nov): the cast are ANIMATION characters, in whatever original cartoon style
  gives the best result with our in-house tools; real NASA video is the main background, with
  characters, ship and screens animated on top. The earlier "photoreal people" rule is retired.
  Designs are our own: never the look of an existing show. Cast must look global (no more than
  one core character per country).
- Bright, colourful pictures and many different places per episode; not mostly inside the ship
  and not dark (owner, 27 Nov). Leads are attractive film-star faces, tastefully presented.
- No AI-disclosure wording in episodes, descriptions or channel copy (owner, 27 Nov). The
  showrunner's position on YouTube's own upload setting is recorded in STATUS.md.
- Speed: the owner wants as many episodes as possible, as fast as possible; run work in parallel.
- Stories mix at least three sources from at least two cultures per episode; inspiration only.
- Guests may be picked by the showrunner. Characters come from all over the world.
- Nothing is published or uploaded without the owner's sign-off.

## Model use
The Fable-for-everything override ended on Fri 27 Nov evening (owner: it used the allowance too
fast). New agents follow the table below: Opus for writers, builders and critics, Sonnet for
mechanical work, Fable only for the showrunner. Do not spawn subagents on Fable.

## Agent hierarchy
| Tier | Model | Does |
|---|---|---|
| Showrunner (main session) | Fable | Talks to owner, rulings, canon, final look/listen checks, approvals |
| Writers and builders | Opus | Outlines, scripts, punch-up, scoring, art direction, one builder per episode |
| Independent critics | Opus | Pacing, continuity, rights, science, QA — never the agent that wrote the thing |
| Mechanical | Sonnet | Downloads, manifests, credits, subtitles, render scripts, benchmarks |

- Builders stop and ask the showrunner for a ruling before expensive or irreversible steps.
- Every script and every finished episode gets an independent second-agent review.
- Agents cannot hear audio. Never call audio "good"; send the owner a listening reel.
- Subagents do not run git; the main session commits.

## Hard rules
- Rights: guest characters must be public domain (see `research/characters/`). No modern
  copyrighted characters, no look-alikes of film/TV designs, no copied dialogue or music.
- Living religions: deities and worshipped figures are never comic characters. Owner decides
  any reverent appearance.
- Footage: only assets logged in `assets/` with source URL, exact credit and licence. Strip
  original audio. No NASA/ESA logos on fictional things; no implied endorsement.
- Honesty on screen: fiction is fiction. Each episode ends with a short "what was real" note.
- Secrets never go in the repo, the chat, or environment variables set by an agent.
- Heavy compute runs as scripts on the cloud machine; keep watchers to one loop, no leaks.
- Large media never goes in git. Models, caches and renders live outside the repo; finished
  files go to Google Drive.

## Where things are
- `canon/` bible, season plans, canon ledger, writers' rulebook
- `research/` v0.1 baseline, character bank, locations, tooling
- `assets/` footage manifests and credits
- `production/` tools and tests; `samples/` small review samples
- `episodes/ENN/` brief, outline, script, shotlist, review, credits, WHERE-I-STOPPED.md
- Google Drive (owner's alumni.iitd account): folder `Universe Undelivered Series for YouTube`
  (renamed 29 Nov from `Secret-Universe-Series`)
  id `1b128WbDC7xrUCYKpxGzg6PyYXZ_s4Z98`; subfolders `01-samples-for-review`
  (`1nONmvgycQCzwYwPkZwBzElXSnHrqFmN2`), `02-episodes` (`15smuw3a-OWq7rsEOB5aiJq4kQUT7ecQ8`),
  `03-channel-kit` (`11vWxvyusNLGXtmJ90D6HAV1sH_lXo7OP`), `00-START-HERE (project paused 29 Nov 2026)`
  (`1DRSHs0Yd9Vs8BHPaCVP11MafsWCEWRi4`).
- Git: develop on branch `claude/fervent-dirac-kbkcyh`.
