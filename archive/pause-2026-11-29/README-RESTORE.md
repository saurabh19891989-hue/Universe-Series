# Pause archive, 29 Nov 2026

The project was paused on 29 Nov 2026. This folder holds what is needed to pick it up on a new
machine, apart from things that can be downloaded again (models, virtualenvs, most of the sample
libraries, raw NASA video). What to install is in `production/ENVIRONMENT.md` and `production/env/`.

## What each part is
- `working-assets/`: the scratch files the latest renderers need, each at its path relative to the
  old scratch folder (`$S`). Contents:
  - every file that sample 7 (`production/tools/toon/s7.py`), its piece builder (`s7_pieces.py`), the
    face builders (`s6_face2.py`, `s6_facetest2.py`) and the sample 7 sound
    (`music/sample7_score.py`, `sfx/sample7_mix.py`) were seen reading, unchanged. That includes the
    instrument samples the sound used (about 45 MB of the libraries). The lists are in `TRACE-<script>.txt`.
  - these whole folders, unchanged: `s6/cast`, `s6/refs`, `s6/raw`, `s6/dialogue`, `s6/scores`, `s7/snd`,
    `s7/dialogue.wav`, `voice2/refs`, `voice2/refs_qwen`, `toon/plates`, `toon/pics`, `fonts`.
  - all other pictures from the Codex image tool and the face, mouth and eye charts and rigs (`cx/`,
    `s5/faces`, `simple/cx`, `simple/chart`, `simple/rig`, `anim/art`, `art/`). To save space these are
    WebP quality 92 (alpha kept), named `<original name>.webp`. A few stay in their original format:
    those where WebP was not smaller, and `simple/cx/p/ref2.png`, which could not be read.
  - `FILES.tsv`: every file here, how it was stored, its original path and its sha256.
  - `DUPLICATES.tsv`: files left out because the same content is already here (and which file that is).
    To restore one, copy the file it points to.
  - Codex run logs (`*.run.log`) were left out on purpose: they matched the credential check.
- `masters-1080p/`: 1080p masters. These are E01 sample 7 (`E01-sample7-mix.mp4` with sound,
  `E01-sample7.mp4` picture, `sample7-mix.wav` final mix); E01 sample 5 with its mix (split into parts,
  see below); and the painted face test, final pass (`E01-sample6-facetest-painted-1080p-picture.mp4`,
  picture only, plus its `...-dialogue.wav`).
- `E01-sample7-final-under10MB.mp4`: a 720p viewing copy of sample 7 (under 9.5 MB).
- `MANIFEST.tsv`: every file in this folder with its size and sha256. Split parts also carry the
  size and sha256 of the whole file.

## Restore the working files into a new scratch folder
```
NEW=/path/to/new/scratchpad
cp -r archive/pause-2026-11-29/working-assets/* "$NEW"/
```
The `.webp` pictures are for reference only. The renderers read the files kept in their original format, which
are the traced ones. To get a PNG back: `python3 -c "from PIL import Image; Image.open('x.png.webp').save('x.png')"`.
The tools still name the old scratch path. See "Hard-coded scratchpad path" in `production/ENVIRONMENT.md`
for a one-line symlink that points the old path at the new folder.

## Join split masters
```
cd archive/pause-2026-11-29/masters-1080p
cat E01-sample5-mix.mp4.part* > E01-sample5-mix.mp4
```

## Check the files
```
cd archive/pause-2026-11-29
tail -n +2 MANIFEST.tsv | awk -F'\t' '{print $3"  "$1}' | sha256sum -c --quiet
sha256sum masters-1080p/E01-sample5-mix.mp4   # after joining: must equal whole_sha256 in MANIFEST.tsv
```
