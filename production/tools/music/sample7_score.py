"""E01 SAMPLE 7 (37.5 s, customs desk opening) - the underscore, against episodes/E01/sample7-shotlist.json.

Cue(bpm=60): one beat = one second of picture time, so every note sits at its picture time.
Shape (no wall-to-wall bed; every entry swells in, every exit rings or fades out):
  0.0- 3.4  Mira's world: a tanpura on F fades in, two santoor 'clock' notes before the stamp lifts (0.42;
            impact 0.58), air for the stamp, page and "Next.", one santoor note on her head turn (2.9)
  3.4-11.9  Jax's colour arrives on his walk: guitar swing + pizz on his footfalls (the picture's walk
            cycle: contacts every 0.556 s), a clarinet head between the lines; it slows with him and
            lands on a soft chord at the stop (10.9) that rings out by ~12 s
 11.9-17.3  air (her reading, his pitch, "aunt")
 17.4-21.0  a bansuri 'hm' before she lifts the form; two soft santoor notes doubling her finger taps (20.38, 20.80)
 22.0-27.3  Jax's plea: clarinet + guitar very low under him, a vibes sparkle after "Section twelve",
            eased out as his hands come down (26.3-27.3) - out before "There are nine sections."
 27.3-29.2  air before his retort; 29.25-31.2 a sly low bassoon under the lean, fading
 32.4-37.5  THE BUTTON on the almost-smile: bansuri Mira cell with a slide, santoor sparkle, harp, a warm
            F(add9) that rings into the picture's fade
Themes: JAX (D Dorian swing head), MIRA (Sa-Re-Ga-Pa-Dha cell on F, santoor clock) - all ours.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sulib import Cue  # noqa: E402
import worldsynth as W  # noqa: E402
from s2_pieces import SYN  # noqa: E402
from sample5_score import at  # noqa: E402

END = 37.5
STEPS = [3.4 + k / 1.8 for k in range(5)] + [6.0 + k / 1.8 for k in range(9)]   # picture walk-cycle contacts


def cue():
    c = Cue("S7-customs-opening", bpm=60, seed=7001)
    for n in ("tanpura", "santoor", "bansuri", "guitar", "bass", "cl", "vibes", "bsn", "harp", "vla"):
        c.track(n, 0)
    # --- 0-3.4 Mira's world
    W.tanpura(c, "tanpura", 0.0, 4.0, sa="F3", cycle=2.0, vel=46)
    c.swell("tanpura", 0.0, 1.6, 20, 100); c.swell("tanpura", 2.4, 3.6, 100, 25)
    # pass 3 picture: stamp lifts 0.42, impact 0.58, page 0.85-2.3, "Next." 1.6, head turn 2.9
    c.note("santoor", "C6", 0.12, 0.3, 40); c.note("santoor", "A5", 0.30, 0.4, 36)   # before the lift: air for the stamp
    c.note("santoor", "G5", 2.90, 0.8, 38)                       # on her head turn
    # --- 3.4-11.9 Jax's walk (his colour arrives)
    for i, t in enumerate(STEPS):
        if t < 10.5:
            v = 52 if t < 6 else (46 if t < 9.8 else 38)
            c.note("bass", ["D2", "A2", "D3", "A2", "C3", "A2"][i % 6], t, 0.4, v, legato=0.5)
    for k in range(5):                                           # swung guitar comp, swelling in
        t0 = 3.55 + k * 1.112
        if t0 < 10.4:
            c.chord("guitar", ["D3", "A3", "C4", "F4"] if k % 2 == 0 else ["G2", "D3", "F3", "B3"], t0, 0.45,
                    40 + 4 * min(k, 2), roll=0.015, legato=0.8)
    at(c, "cl", "D5:q A4:u D5:t E5:u F5:t ~E5:q", 3.6, 0.517, 56)          # before his first line (6.25)
    c.swell("cl", 3.6, 4.4, 40, 100)
    at(c, "cl", "D4:q A3:u D4:t E4:q", 9.95, 0.6, 44)                       # tiny, under her read, slowing
    # the stop at 10.9: a soft landing chord that rings out (no hard exit)
    c.chord("guitar", ["D3", "A3", "D4", "F#4"], 10.9, 1.6, 50, roll=0.03, legato=1.0)
    c.note("vibes", "A5", 10.92, 1.5, 40)
    # --- 17.4-21.0 her reaction and the taps
    at(c, "bansuri", "A5:e C6:q", 17.45, 0.45, 46)
    c.bend("bansuri", 17.45 + 0.45 * 0.5, 17.45 + 0.45 * 0.5 + 0.2, -150, 0)
    c.note("santoor", "F5", 20.38, 0.3, 34); c.note("santoor", "C6", 20.80, 0.5, 32)   # on the two taps
    # --- 22.0-27.3 Jax's plea (very low under him), eased out by 27.3
    for k in range(4):
        t0 = 22.2 + k * 1.03
        c.chord("guitar", ["D3", "A3", "C4", "F4"] if k % 2 == 0 else ["G2", "D3", "F3", "B3"], t0, 0.45, 38, roll=0.015)
        c.note("bass", "D2" if k % 2 == 0 else "G1", t0, 0.5, 44, legato=0.5)
    at(c, "cl", "D4:q A3:u D4:t E4:u F4:t ~E4:h", 22.3, 0.52, 46)
    c.swell("cl", 22.3, 23.0, 30, 90); c.swell("cl", 25.6, 27.2, 90, 0)
    c.note("vibes", "D6", 25.45, 0.6, 42); c.note("vibes", "A6", 25.7, 1.0, 36)
    c.chord("guitar", ["D3", "A3", "D4"], 26.35, 1.0, 34, roll=0.03, legato=1.0)
    # --- 29.25-31.2 the lean: one sly low bassoon, swelling in and away
    c.note("bsn", "A2", 29.25, 1.7, 46, legato=1.0); c.note("bsn", "G2", 30.95, 0.4, 36, legato=1.0)
    c.swell("bsn", 29.25, 29.8, 20, 80); c.swell("bsn", 30.3, 31.3, 80, 10)
    # --- 32.4-37.5 the button on the almost-smile
    W.tanpura(c, "tanpura", 32.2, 5.3, sa="F3", cycle=2.0, vel=44)
    c.swell("tanpura", 32.2, 33.2, 15, 90); c.swell("tanpura", 35.6, 37.4, 90, 0)
    at(c, "bansuri", "G5:e A5:e ~C6:h.", 32.45, 0.42, 58)
    c.bend("bansuri", 32.45 + 0.42, 32.45 + 0.42 + 0.3, -200, 0)
    c.swell("bansuri", 32.45, 33.0, 50, 95); c.swell("bansuri", 33.6, 34.6, 95, 40)
    for k, p in enumerate(("F5", "G5", "A5", "C6")):
        c.note("santoor", p, 33.0 + k * 0.16, 0.6, 34 + 2 * k, legato=1.0)
    c.chord("vla", ["F3", "C4", "G4", "A4"], 33.2, 4.2, 34, legato=1.0)
    c.swell("vla", 33.2, 34.0, 20, 85); c.swell("vla", 35.6, 37.4, 85, 0)
    for k, p in enumerate(("F3", "C4", "G4", "A4", "C5")):
        c.note("harp", p, 33.25 + k * 0.14, 2.0, 40, legato=1.4)
    mix = {
        "tanpura": SYN("tanpura", lvl=-31, pan=-0.35, width=0.8, depth="back", send=0.45, group="harmony"),
        "santoor": SYN("santoor", lvl=-29, pan=0.4, width=0.6, depth="mid", send=0.4, group="melody"),
        "bansuri": SYN("bansuri", lvl=-24, pan=0.25, width=0.4, depth="mid", send=0.45, group="melody"),
        "guitar": dict(inst="guitar", lvl=-27, pan=-0.35, width=0.5, depth="mid", send=0.25, group="rhythm"),
        "bass": dict(inst="pizz", lvl=-27, pan=-0.1, width=0.4, depth="mid", send=0.25, group="bass"),
        "cl": dict(inst="cl", lvl=-25, pan=-0.25, width=0.4, depth="mid", send=0.35, group="melody"),
        "vibes": dict(inst="vibes", lvl=-29, pan=0.1, width=0.6, depth="mid", send=0.5, group="melody"),
        "bsn": dict(inst="bsn", lvl=-27, pan=-0.2, width=0.4, depth="mid", send=0.35, group="melody"),
        "harp": dict(inst="harp3", lvl=-30, pan=0.4, width=0.6, depth="mid", send=0.5, group="harmony"),
        "vla": dict(inst="vla", lvl=-32, pan=0.1, width=0.9, depth="back", send=0.55, group="harmony"),
    }
    return c, mix, dict(dur=END, hall="Scala Milan Opera Hall", target=-20.0, fade_s=1.5)


if __name__ == "__main__":
    import soundfile as sf
    import v3mix
    c, mix, m = cue()
    y, _ = v3mix.render(c, mix, m["dur"], hall=m["hall"], target=m["target"], fade_s=m["fade_s"])
    sf.write(sys.argv[1], y, 48000, subtype="FLOAT")
    print("cue written", sys.argv[1], len(y) / 48000)
