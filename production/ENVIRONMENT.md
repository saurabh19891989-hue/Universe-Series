# Environment record (pause of 29 Nov 2026)

What a new machine must install to run the pipeline again. Recorded from the cloud machine on
29 Nov 2026, just before the pause. Exact package lists are in `production/env/`.

## Base system
- OS: Ubuntu 24.04.5 LTS (x86_64, 4 CPU, 15 GB RAM, no GPU used).
- Default Python: `python3` = Python 3.13.18 (`/usr/local/bin/python3`). Python 3.11 and 3.12 are also
  installed from apt (`/usr/bin/python3.11`, `/usr/bin/python3.12`); two voice venvs need them.
- `uv` 0.11.32 (`~/.local/bin/uv`) made the two voice2 venvs.
- ffmpeg 6.1.1-3ubuntu5 (apt `ffmpeg`).
- apt also had: `sox` 14.4.2, `fluidsynth` 2.3.4, `libsndfile1` 1.2.2, `fonts-dejavu-core` 2.37
  (the renderers draw subtitles in "DejaVu Sans").
- Node 22.23.5 at `/opt/node22` (needed for the Codex CLI).

## System Python packages (default `python3`)
Full list: `production/env/system-python3-requirements.txt` (130 packages). The renderers
(`production/tools/toon/*`, `music/*`, `sfx/*`) run on this Python, no venv. The key ones:
numpy 2.5.3, opencv-python-headless and opencv-contrib-python 5.1.0.95, skia-python 144.1,
soundfile 0.14.0, pyloudnorm 0.2.0, scipy 1.18.1, pillow 13.0.0.post1, mido 1.3.3, onnxruntime 1.29.0.
Install: `python3 -m pip install -r production/env/system-python3-requirements.txt`.

## Virtualenvs (all lived in the scratchpad; rebuild them, do not copy)
`$S` = the scratchpad.

| Venv | Python | What it is for (from the tools that name it) | Package list |
|---|---|---|---|
| `$S/voice/v_main` | 3.13.18 (stdlib venv) | Kokoro voices (kokoro-onnx 0.6.1) and word-error checks (faster-whisper 1.2.1, jiwer): `voice/recast_kokoro.py`, `recast_lines.py`, `recast_pick.py`, `recast_reel.py`, `recast_wer.py`, `bakeoff_reel.py`, `bakeoff_wer.py` | `env/voice-v_main-requirements.txt` |
| `$S/voice2/v_qwen` | 3.12.3 (uv) | Qwen3-TTS voice design for the recast (qwen-tts 0.1.1, torch 2.15 CPU), voice measurements (librosa, parselmouth): `voice/recast_design.py`, `qwen_design_casting.py`, `recast_measure.py`, `bakeoff_analyze.py` | `env/voice2-v_qwen-requirements.txt` |
| `$S/voice2/v_cbx` | 3.11.18 (uv) | Chatterbox-Turbo voice cloning and speaker similarity (chatterbox-tts 0.1.7, torch 2.6.0 CPU): `voice/recast_cbx.py`, `recast_similarity.py`, `bakeoff_consistency.py` | `env/voice2-v_cbx-requirements.txt` |
| `$S/motion/v` | 3.13.18 (stdlib venv) | Image-to-video calls to a hosted Hugging Face space (gradio_client): `$S/motion/i2v.py`, see `production/MOTION-PIPELINE.md`. Not used by samples 5-7. | `env/motion-v-requirements.txt` |

Rebuild, for example:
```
python3 -m venv $S/voice/v_main && $S/voice/v_main/bin/pip install -r production/env/voice-v_main-requirements.txt
uv venv -p 3.12 $S/voice2/v_qwen && uv pip install --python $S/voice2/v_qwen/bin/python -r production/env/voice2-v_qwen-requirements.txt
uv venv -p 3.11 $S/voice2/v_cbx  && uv pip install --python $S/voice2/v_cbx/bin/python  -r production/env/voice2-v_cbx-requirements.txt
python3 -m venv $S/motion/v && $S/motion/v/bin/pip install -r production/env/motion-v-requirements.txt
```
The torch wheels are the CPU builds (`+cpu`): add `--extra-index-url https://download.pytorch.org/whl/cpu`.

## Rhubarb Lip Sync
- Version 1.13.0 (Linux build, MIT licence). Binaries were at
  `$S/anim/rhubarb-dl/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb` (with `rh.zip`) and a second copy at
  `$S/toon/dl/rh/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb`.
- No log or script in the repo records the download URL. The zip name matches the official GitHub
  release: `https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.13.0/Rhubarb-Lip-Sync-1.13.0-Linux.zip`
  (this URL is inferred, not read from a log).
- Used by `production/tools/anim/lipsync.py --rhubarb PATH`; its mouth cues for samples 6-7 are in
  `$S/s6/lips` (saved in the pause archive).

## Codex CLI (pictures)
- `codex-cli 0.172.0`, installed as the npm package `@openai/codex` under `/opt/node22`.
- Sign in again on the new machine with the owner's ChatGPT account. Nothing about its login was recorded.

## Model files (names only: re-download, they are not archived)
- `$S/voice2/hf` (Hugging Face cache, 8.1 GB):
  - `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`: model.safetensors 3833 MB, speech_tokenizer/model.safetensors 682 MB, configs and tokenizer files.
  - `ResembleAI/chatterbox-turbo`: t3_turbo_v1.safetensors 1916 MB, s3gen.safetensors 1057 MB, s3gen_meanflow.safetensors 1065 MB, ve.safetensors 5.7 MB, conds.pt, tokenizer files.
  - `onnx-community/snac_24khz-ONNX`: onnx/decoder_model.onnx 53 MB.
- `$S/voice/models` (701 MB):
  - `kokoro/`: kokoro-v1.0.onnx 326 MB, voices-v1.0.bin 28 MB (the series voices).
  - `piper/`: en_GB-cori-high 114 MB, en_GB-vctk-medium 77 MB, en_US-joe-medium, en_GB-alan-medium, en_GB-northern_english_male-medium (63 MB each) with their .json files (bake-off only).
- `$S/voice/whisper` (464 MB): `Systran/faster-whisper-small` (model.bin 484 MB, tokenizer, vocabulary).

## Sample libraries (names and sizes only: re-download)
Their sources, exact versions and licences are logged in `assets/audio-sources.json`; the fetch scripts
are `production/tools/music/fetch_libs.sh` and `fetch_libs_v3.sh`.
- `$S/music/libs`: `vpo_dl` (Virtual Playing Orchestra 3, 1.3 GB with zips), `gugs` (GeneralUser GS, 31 MB),
  `fs` (1.3 MB), and three small VSCO-2-CE / VCSL index json files.
- `$S/audio2/libs`: `vcsl` (Versilian Community Sample Library, sfz branch, 1.9 GB), `freepats` (Spanish
  classical guitar, 20 MB, plus 7 MB download), `voxengo` (IM Reverbs impulse responses, 14 MB, plus 6.8 MB download).
- `$S/audio2/fx_real` (86 MB): recorded effects (Freesound CC0, logged in the same file). The files that
  sample 7 uses are in the pause archive.

## Hard-coded scratchpad path
The old scratchpad was
`/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad`.
A new session gets a different one. These files in `production/tools` name the old session id
(57 lines in 54 files); `toon/s7.py` and `toon/s6_facetest2.py` inherit it from `toon/s5_build.py`.
`music/v3mix.py` splits the path over two lines, and `archive/build.py` also names the old uploads
folder `/root/.claude/uploads/<old id>`.

| File | Lines |
|---|---|
| `anim/e01_test_build.py` | 1 |
| `archive/build.py` | 2 |
| `archive/card.py` | 1 |
| `archive/vault.py` | 1 |
| `datavis/make_all.py` | 1 |
| `datavis/make_stills.py` | 1 |
| `edit/make_extra_visuals.py` | 1 |
| `edit/render.py` | 1 |
| `look/codex_image.py` | 1 |
| `look/vertex_image.py` | 1 |
| `music/fetch_libs.sh` | 1 |
| `music/fetch_libs_v3.sh` | 1 |
| `music/render_all.sh` | 1 |
| `music/sulib.py` | 1 |
| `music/v3mix.py` | 1 |
| `sfx/build_sfx.py` | 1 |
| `sfx/fetch_fx_e01.sh` | 1 |
| `sfx/fx3.py` | 1 |
| `sfx/plans/e01_customs_plan.py` | 1 |
| `sfx/sample7_mix.py` | 1 |
| `toon/build_e01_desk.py` | 1 |
| `toon/build_e01_desk4.py` | 1 |
| `toon/build_sample5.py` | 1 |
| `toon/make_pictures.sh` | 1 |
| `toon/s5_animatic.py` | 1 |
| `toon/s5_build.py` | 1 |
| `toon/s5_jobs.py` | 1 |
| `toon/s5_pictures.py` | 1 |
| `toon/s5_proof.py` | 1 |
| `toon/s5b_jobs.py` | 1 |
| `toon/s6_face.py` | 1 |
| `toon/s6_face2.py` | 1 |
| `toon/s7_pieces.py` | 1 |
| `toon/toon4_pictures.py` | 1 |
| `toon_simple/common.py` | 1 |
| `toon_simple/cx.py` | 1 |
| `toon_simple/pictures.py` | 1 |
| `voice/bakeoff_analyze.py` | 1 |
| `voice/bakeoff_common.py` | 1 |
| `voice/bakeoff_consistency.py` | 1 |
| `voice/bakeoff_reel.py` | 1 |
| `voice/bakeoff_wer.py` | 1 |
| `voice/cast_select.py` | 1 |
| `voice/common.py` | 1 |
| `voice/dialogue_stems.py` | 2 |
| `voice/name_probe.py` | 1 |
| `voice/qwen_design_casting.py` | 1 |
| `voice/recast_design.py` | 1 |
| `voice/recast_kokoro.py` | 1 |
| `voice/recast_reel.py` | 1 |
| `voice/recast_wer.py` | 1 |
| `voice/tableread.py` | 2 |
| `voice/tableread_check.py` | 1 |
| `voice/voice_fingerprint.py` | 1 |

Some docs (`production/MOTION-PIPELINE.md` and one other `.md`) also show the old path.

Proposed one-line fix (not applied). With `NEW` set to the new scratchpad, the simplest way, with no
code change, is a symlink from the old path to the new one:
```
mkdir -p /tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136 && ln -sfn "$NEW" /tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad
```
Or, to change the code for good, replace the old session id with the new one. That also catches the
path that `v3mix.py` splits over two lines (`NEWID` = the new session id):
```
grep -rlZ 3757f133-43aa-510b-bfaf-b45b089ed136 production/tools --exclude-dir=__pycache__ | xargs -0 sed -i "s/3757f133-43aa-510b-bfaf-b45b089ed136/$NEWID/g"
```
A later clean-up could read one `SU_SCRATCH` variable everywhere (`sfx/fx3.py` already reads `SU_SCRATCH_ROOT`).

## Restoring the working files
Working assets (pictures, face charts, plates, dialogue, sound) are in the pause archive on Google Drive
(`pause-archive/`, see its `README-RESTORE.txt`). Unpack `B-working-assets` into the new scratchpad
before running `toon/s7.py`.
