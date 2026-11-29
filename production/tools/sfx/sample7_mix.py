#!/usr/bin/env python3
"""E01 sample 7 (37.5 s customs-desk opening) - effects, dialogue chain and final mix.

python3 sample7_mix.py CUE.wav OUT_DIR [--fx-times times.json]
  CUE.wav : the score (production/tools/music/sample7_score.py CUE.wav)
  OUT_DIR : sample7-mix.wav (48 kHz 24-bit stereo, exactly 37.5 s), sample7-stem-{music,effects,dialogue}.wav,
            sample7-report.json
  --fx-times: JSON {name: seconds or [seconds...]} overriding any entry of FX_TIMES below, so a picture
            re-time only needs new numbers (effects live on their own stem; re-run takes ~15 s).

Sync points (pass 3 picture, 29 Nov): the coordinator's renderer keyframes and frame checks, the stamp impact
re-checked here (frame 14 = 0.583 s; desk shake visible from frame 15); taps 20.38 / 20.80 (first touch 20.0); footsteps from the builder's walk cycle
(production/tools/toon/s7.py: contact every 1/1.8 s from each walk shot's start; stop 10.9).
Mira gets the LIGHTER chain (recast voice D2 is already light: <250 Hz 11 %): gentle high-pass, no low-mid
scoop, a small presence lift, 2:1 compression, light de-ess. Jax: the v3 chain. Hall: Masonic Lodge, -21 dB.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "music"))
sys.path.insert(0, HERE)
import dsp  # noqa: E402
import fx3  # noqa: E402
import mix3  # noqa: E402

SR = 48000
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SL = json.load(open(os.path.join(REPO, "episodes", "E01", "sample7-shotlist.json")))
SCR = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
E = os.path.join(SCR, "e01", "sfx")
R = os.path.join(SCR, "audio2", "fx_real")
IR = os.path.join(SCR, "audio2", "libs", "voxengo", "Masonic Lodge.wav")
TOTAL = SL["duration_s"]
N = int(round(TOTAL * SR))

FX_TIMES = {      # pass 3 picture (29 Nov): renderer keyframes + frame checks
    "stamp": 0.583, "page_turn": 1.45, "page_settle": 2.2,
    "steps_walk": [3.4 + k / 1.8 for k in range(5)],               # S2a knee-up pass (louder, closer)
    "steps_track": [6.0 + k / 1.8 for k in range(9)],              # S2b tracking, slowing to the stop
    "stop": 10.9,
    "jax_cloth": [13.15, 16.45],                                    # pitch start, retort
    "jax_long_cloth": [[22.0, 1.2], [24.9, 0.6], [26.05, 0.95], [29.15, 0.45]],  # [start, length]: plea up, beat, down, lean
    "jax_dip": 22.15,                                               # shoulder dip inside the plea
    "mira_cloth": [1.45, 2.9, 18.1],                                # looks up, head turn, lifts the form
    "form_lift": 18.15, "form_settle": 19.0, "tap_touch": 20.0, "taps": [20.38, 20.80],
    "form_lower": [21.1, 0.75],
    "lean_creak": 29.45,
}

MUSIC_SPOT = [(3.4, 6.2, -2.0), (32.3, 37.5, -3.0)]   # walk a touch lower; the button kept small

# Mira: lighter chain (owner approved her recast voice as is); Jax: the v3 chain
CHAIN = {"MIRA": dict(hp=80, eq=[("peak", 3200, 0.8, 1.2)], ratio=2.0, thr_rel=4.0, deess=6500, deess_rel=-13),
         "JAX": dict(hp=95, eq=[("peak", 220, 1.0, -2.5), ("peak", 3200, 0.9, 2.5), ("hs", 9000, 0.7, 1.5)],
                     ratio=3.0, thr_rel=2.0, deess=5500, deess_rel=-16)}
PAN = {"wide": {"MIRA": 0.2}, "walk": {"JAX": 0.0}, "track": {"JAX": 0.0, "MIRA": 0.25},
       "ots": {"MIRA": 0.15, "JAX": -0.25}, "cu": {}}


def z():
    return np.zeros((N, 2), np.float32)


def add(bus, x, t, g=0.0):
    i = int(round(t * SR))
    j = min(N, i + len(x))
    if j > i:
        bus[i:j] += x[:j - i] * dsp.db(g)


def ld(name, d=E):
    return fx3.load(os.path.join(d, name))


def dialogue():
    bus = z(); room_in = z(); key = np.zeros(N, np.float32)
    for l in SL["dialogue"]:
        who = l["id"].split("_")[-1]
        c = CHAIN[who]
        x = mix3.mono(l["src"])
        y = dsp.eq(x[:, None], [("hp", c["hp"], 0.7)] + list(c["eq"]))[:, 0]
        lvl = 20 * np.log10(np.sqrt((y[np.abs(y) > 1e-4] ** 2).mean()) + 1e-9)
        y = dsp.compressor(y, lvl + c["thr_rel"], c["ratio"], 0.01, 0.15, 8)
        y = dsp.deesser(y, c["deess"], lvl + c["deess_rel"], 3.0)
        y = y * dsp.db(-23.0 - dsp.loudness(np.stack([y, y], 1)))
        sh = [s for s in SL["shots"] if s["start_s"] <= l["start_s"] + 0.05 < s["end_s"]][0]
        p = PAN.get(sh["kind"], {}).get(who, 0.0)
        st = dsp.pan(y, p)
        add(bus, st, l["start_s"]); add(room_in, st, l["start_s"])
        a = int(l["start_s"] * SR)
        key[a:a + len(y)] = np.maximum(key[a:a + len(y)], (np.abs(y) > 1e-3).astype(np.float32)[:N - a])
    from scipy.ndimage import maximum_filter1d
    key = maximum_filter1d(key, int(0.12 * SR))
    ir = dsp.load_ir(IR)
    wet = dsp.convolve(dsp.eq(room_in, [("hp", 300, 0.7), ("lp", 6500, 0.7)]), ir, 0.02, -21)
    return bus + wet, key, ir


def strap_tick(rng):
    """a tiny buckle/strap tick (ours): a filtered click with a short 3.1 kHz ring"""
    t = np.arange(int(0.06 * SR)) / SR
    x = rng.standard_normal(len(t)) * np.exp(-t / 0.002) * 0.6 + np.sin(2 * np.pi * 3100 * t) * np.exp(-t / 0.018) * 0.4
    x = dsp.eq(x[:, None].astype(np.float32), [("hp", 1500, 0.7)])[:, 0]
    return np.stack([x, x], 1)


def effects(T, ir, rng):
    fx = z(); room_in = z(); beds = z()

    def bed(name, d, gain_lufs, hp, frm=0.0):
        x = fx3.load(os.path.join(d, name))[int(frm * SR):]
        while len(x) < N:
            x = np.concatenate([x, x])
        x = dsp.eq(x[:N], [("hp", hp, 0.7)])
        x = x * dsp.db(gain_lufs - dsp.loudness(x[:20 * SR]))
        f = int(0.6 * SR); x[:f] *= np.linspace(0, 1, f, dtype=np.float32)[:, None]
        g = int(1.5 * SR); x[-g:] *= np.linspace(1, 0, g, dtype=np.float32)[:, None]
        return x
    beds += bed("roomtone_large_interior_ac.wav", R, -49, 70, 3)
    beds += bed("roomtone_empty_office_hallway.wav", R, -48, 80, 5)
    beds += bed("customs_hall_roomtone_loop.wav", E, -50, 60)
    beds += bed("fluorescent_hum_store.wav", R, -56, 110, 10)

    def hit(x, t, rel_db, pan=0.0, dist=0.0, send=-14, var=True):
        y = fx3.vary(x, rng) if var else x
        y = fx3.place(fx3.norm_peak(y, -9 + rel_db), pan, dist)
        add(fx, y, t); add(room_in, y * dsp.db(send), t)
    # the routine stamp in the wide (lighter than the SEIZED stamp: less sub), and the page
    st = fx3.stamp(rng)
    st = dsp.eq(st, [("hp", 70, 0.7)])
    hit(st, T["stamp"], -8, 0.2, 0.35, -8, var=False)
    hit(fx3.first_hit(ld("paper_rustling.wav", R), length=0.6), T["page_turn"], -17, 0.2, 0.35, -10)
    # footsteps: one take cut into single steps, on the picture's contacts; the walk pass closer
    steps = mix3.slice_onsets(ld("footsteps_shoes_hard_floor.wav", R), -22, 0.3, len_s=0.32)
    cloth = mix3.slice_onsets(ld("clothing_movement.wav", R), -18, 0.4, len_s=0.4)
    tick = strap_tick(rng)
    for k, t in enumerate(T["steps_walk"]):
        hit(dsp.eq(steps[k % len(steps)], [("hp", 90, 0.7)]), t, -11 - (k % 2) * 1.0, -0.05, 0.0, -10)
        if k % 2 == 1:
            hit(tick, t + 0.05, -26, -0.1)
        hit(dsp.eq(cloth[k % len(cloth)], [("hp", 250, 0.7)]), t - 0.12, -25, -0.05)
    for k, t in enumerate(T["steps_track"]):
        slow = max(0.0, (t - 9.8) / 1.1)                          # softer as he eases to the stop
        hit(dsp.eq(steps[(k + 3) % len(steps)], [("hp", 90, 0.7)]), t, -14 - (k % 2) - 5 * slow, 0.0, 0.1, -9)
        if k % 2 == 0:
            hit(tick, t + 0.05, -28, 0.05)
    sc = fx3.vary(steps[2], rng, 120)
    sc = dsp.eq(np.concatenate([sc, np.zeros((int(0.2 * SR), 2), np.float32)]), [("lp", 2500, 0.7)])
    hit(sc, T["stop"], -19, 0.0, 0.1, -9, var=False)               # the stop: a soft scuff
    hit(dsp.eq(cloth[3], [("hp", 200, 0.7)]), T["stop"] + 0.02, -22, 0.0)
    for k, t in enumerate(T["jax_cloth"]):
        hit(dsp.eq(cloth[(k + 1) % len(cloth)], [("hp", 200, 0.7)]), t, -21, -0.2 if t < 16.2 else 0.0)
    # the longer moves: a cloth take stretched over the move (slowed, faded in and out), not one swish
    long_take = ld("clothes_walking_foley.wav", R)
    for k, (t, d) in enumerate(T["jax_long_cloth"]):
        seg = long_take[int((3.0 + 4.1 * k) * SR):int((3.0 + 4.1 * k) * SR) + int(d * 0.8 * SR)]
        seg = fx3.vary(seg, rng, 0, 0.5)
        n = int(d * SR); pos = np.linspace(0, len(seg) - 2, n)                  # stretch to the move's length
        i0 = pos.astype(int); fr = (pos - i0)[:, None]; seg = seg[i0] * (1 - fr) + seg[i0 + 1] * fr
        f = int(min(0.25, d / 3) * SR)
        seg[:f] *= np.linspace(0, 1, f, dtype=np.float32)[:, None]; seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        seg = dsp.eq(seg.astype(np.float32), [("hp", 220, 0.7), ("lp", 7000, 0.7)])
        hit(seg, t, -20 if k != 1 else -17, 0.0, 0.0, -14, var=False)
    hit(dsp.eq(cloth[2], [("hp", 200, 0.7)]), T["jax_dip"], -22, 0.0)
    for k, t in enumerate(T["mira_cloth"]):
        hit(dsp.eq(cloth[(k + 4) % len(cloth)], [("hp", 260, 0.7)]), t, -25 if k < 2 else -23, 0.15 if t < 3.4 else 0.0)
    # the page: turn and settle
    hit(fx3.first_hit(ld("paper_slip_rustle.wav"), length=0.4), T["page_settle"], -24, 0.2, 0.35, -10)
    # the form: lift, settle, first touch (soft), two taps, then lowered (paper + cloth, soft)
    hit(dsp.eq(ld("paper_slip_rustle.wav"), [("hp", 300, 0.7)]), T["form_lift"], -18, 0.0)
    hit(fx3.first_hit(ld("paper_card_slide_and_tap.wav"), length=0.25), T["form_settle"], -22, 0.0)
    knock = dsp.eq(fx3.first_hit(ld("bang_table_desk.wav", R), length=0.15), [("hp", 900, 0.7), ("lp", 6000, 0.7)])
    hit(knock, T["tap_touch"], -24, 0.05, 0.0, -12)
    for k, t in enumerate(T["taps"]):
        hit(knock, t, -15 - k, 0.05, 0.0, -12)
    t, d = T["form_lower"]
    pr = fx3.first_hit(ld("paper_rustling.wav", R), length=d)
    f = int(0.15 * SR); pr[:f] *= np.linspace(0, 1, f, dtype=np.float32)[:, None]
    hit(dsp.eq(pr, [("hp", 300, 0.7)]), t, -22, 0.0, 0.0, -12)
    hit(dsp.eq(cloth[5 % len(cloth)], [("hp", 260, 0.7)]), t + 0.1, -25, 0.0)
    creak = mix3.slice_onsets(ld("office_chair_creaky.wav", R), -16, 0.5, len_s=0.5)
    hit(dsp.eq(creak[1 % len(creak)], [("lp", 2000, 0.7), ("hp", 200, 0.7)]), T["lean_creak"], -27, 0.0)
    fx += dsp.convolve(room_in, ir, 0.015)
    return fx, beds


def clarity(lines, dlg, bed):
    from scipy.signal import butter, sosfilt
    sos = butter(4, [1000, 4000], btype="band", fs=SR, output="sos")
    out = []
    for l in lines:
        a = int(l["start_s"] * SR); b = int((l["start_s"] + l["dur"]) * SR)
        d = sosfilt(sos, dlg[a:b].mean(1)); e = sosfilt(sos, bed[a:b].mean(1))
        out.append(round(float(10 * np.log10((d ** 2).mean() + 1e-20) - 10 * np.log10((e ** 2).mean() + 1e-20)), 1))
    return out


def main(cue, out_dir, times=None):
    T = dict(FX_TIMES)
    if times:
        T.update(json.load(open(times)))
    rng = np.random.default_rng(7)
    dlg, key, ir = dialogue()
    m, _ = sf.read(cue, dtype="float32", always_2d=True)
    mus = z(); mus[:min(N, len(m))] = m[:N] * dsp.db(-7.0)
    for t0, t1, gdb in MUSIC_SPOT:                     # eased spot gains (0.4 s ramps)
        g = np.ones(N, np.float32); a, b, r = int(t0 * SR), int(t1 * SR), int(0.4 * SR)
        g[a:b] = dsp.db(gdb); g[max(0, a - r):a] = np.linspace(1, dsp.db(gdb), a - max(0, a - r))
        g[b:b + r] = np.linspace(dsp.db(gdb), 1, len(g[b:b + r])); mus *= g[:, None]
    mus, _ = dsp.band_duck(mus, key, -9.0, -3.5, attack_s=0.08, release_s=0.6)    # eased duck, no pumping
    fx, beds = effects(T, ir, rng)
    lines = SL["dialogue"]
    fixes = {}
    for _ in range(4):
        cl = clarity(lines, dlg, mus + fx + beds)
        bad = [(l, c) for l, c in zip(lines, cl) if c < 12.0]
        if not bad:
            break
        for l, c in bad:
            need = min(10.0, 12.5 - c)
            a = int((l["start_s"] - 0.3) * SR); b = int((l["start_s"] + l["dur"] + 0.3) * SR)
            g = np.ones(N, np.float32); r = int(0.3 * SR)
            g[a:b] = dsp.db(-need)
            g[max(0, a - r):a] = np.linspace(1, dsp.db(-need), a - max(0, a - r))
            g[b:b + r] = np.linspace(dsp.db(-need), 1, len(g[b:b + r]))
            mus *= g[:, None]
            fixes[l["id"]] = round(fixes.get(l["id"], 0) + need, 1)
    mix = dlg + mus + fx + beds
    pre = dsp.loudness(mix)
    out = dsp.normalise(mix, -16.0, -2.0)[:N]
    gain = dsp.db(dsp.loudness(out) - pre)
    os.makedirs(out_dir, exist_ok=True)
    sf.write(os.path.join(out_dir, "sample7-mix.wav"), out, SR, subtype="PCM_24")
    stems = {"music": mus, "effects": fx + beds, "dialogue": dlg}
    for k, v in stems.items():
        sf.write(os.path.join(out_dir, f"sample7-stem-{k}.wav"), (v * gain)[:N].astype(np.float32), SR, subtype="PCM_24")
    cl = clarity(lines, dlg, mus + fx + beds)
    rep = dict(duration_s=round(len(out) / SR, 4), samples=len(out), lufs=round(dsp.loudness(out), 2),
               true_peak_dbtp=round(dsp.true_peak_db(out), 2),
               clarity_db={l["id"]: c for l, c in zip(lines, cl)}, music_pulled_down_db=fixes,
               stem_lufs={k: round(dsp.loudness((v * gain)[:N]), 1) for k, v in stems.items()}, fx_times=T)
    json.dump(rep, open(os.path.join(out_dir, "sample7-report.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k != "fx_times"}, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[a.index("--fx-times") + 1] if "--fx-times" in a else None)
