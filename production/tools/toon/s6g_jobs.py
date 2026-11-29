#!/usr/bin/env python3
"""SAMPLE 6 stage A2 fix pass (QA rows): gaze/blink in-between eye charts, Mira's tap arm from the shoulder,
extra form in-betweens, Jax's second plea drawing, the Baron's gloved finger drawings.
usage: s6g_jobs.py wave1|wave2|NAME..."""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
import s6f_jobs as F
O = B.O
EYES2 = ("Make a second EYE CHART for animation: a 3 by 4 grid (3 rows of 4) of twelve equal cells " + F.GRID +
         "The crop is the UPPER FACE from the hairline down to the tip of the nose. The eyes are IDENTICAL in every cell to reference image 1 "
         "(same eye shape and size, iris colour, lashes, eyeliner, same eyebrow shape); only the gaze and the eyelids change, by small amounts. "
         "Row 1: (1) gaze halfway to the left; (2) gaze halfway to the right; (3) gaze halfway down; (4) gaze halfway up. "
         "Row 2: (5) looking LEFT with the upper lids three-quarters open; (6) looking LEFT with lids half closed; (7) looking LEFT with lids "
         "nearly closed; (8) looking DOWN with lids half closed. Row 3: (9) looking RIGHT with the upper lids three-quarters open; (10) looking "
         "RIGHT with lids half closed; (11) eyes open a LITTLE wider than in the reference (same eye shape, NOT bigger or rounder), eyebrows "
         "raised a little; (12) halfway between the reference and cell 11.")
GLOVE = ("His hands wear pale grey-white pressure-suit gloves with a gold cuff ring at the wrist (never bare skin, never brown leather).")
ED = F.EDIT
JOBS = {
 "FC_eyes2_J": (EYES2.format(who=F.WHO["J"]), [F.BASE["J"]]),
 "FC_eyes2_M": (EYES2.format(who=F.WHO["M"]), [F.BASE["M"]]),
 "FC_eyes2_B": (EYES2.format(who=F.WHO["B"]), [F.BASE["B"]]),
 "BG2_finger": (ED.format(d="one gloved hand is raised beside his helmet, well above the bottom of the frame, with the index finger pointing straight up: a grand storyteller's gesture. " + GLOVE), [F.BASE["B"]]),
 "JG2_plea2": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, face, hair, costume and framing. Change only: both open hands are lifted a little higher and spread a little wider apart, palms up, an emphatic 'come on' beat; same hand size and style.", [f"{O}/JG_plea.png"]),
 "MG2_tA": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical (same head, face, hair, the SAME form in the same hand at the same place, same framing, flat green background). Change only: her OTHER arm, in its indigo sleeve, starts to come up from her side: the forearm rising across her waist, the hand (her own style, skin tone and size) at the level of her lower chest, relaxed, index finger starting to extend. The whole arm is visible from the shoulder.", [f"{O}/MG_form.png"]),
}
W2 = {
 "MG2_tB": (F.INB.format(f="half"), [f"{O}/MG2_tA.png", f"{O}/MG_tap.png"]),
 "MG2_h05": (F.INB.format(f="half"), [f"{O}/M5_cu.png", f"{O}/MG_h1.png"]),
 "MG2_h25": (F.INB.format(f="half"), [f"{O}/MG_h2.png", f"{O}/MG_h3.png"]),
 "BG2_h2": (F.INB.format(f="half") + " " + GLOVE, [F.BASE["B"], f"{O}/BG2_finger.png"]),
 "BG2_wag": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, helmet, face, costume and framing. Change only: the raised gloved finger is tipped forward toward the camera-right a little, mid-wag, the same glove, size and position of the wrist. " + GLOVE, [f"{O}/BG2_finger.png"]),
 "BG2_low": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, helmet, face, costume and framing. Change only: the gloved hand has dropped to chest height, still loosely pointing up, the same glove and size. " + GLOVE, [f"{O}/BG2_finger.png"]),
}
W3 = {"BG2_h1": (F.INB.format(f="half") + " " + GLOVE, [F.BASE["B"], f"{O}/BG2_h2.png"]),
      "BG2_h3": (F.INB.format(f="half") + " " + GLOVE, [f"{O}/BG2_h2.png", f"{O}/BG2_finger.png"])}
B.ALL.update(JOBS); B.ALL.update(W2); B.ALL.update(W3)
if __name__ == "__main__":
    a = sys.argv[1:]
    sel = list(JOBS) if a == ["wave1"] else list(W2) if a == ["wave2"] else list(W3) if a == ["wave3"] else a
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(B.run, sel):
            print(n, rc, out.replace("\n", " ")[:120], flush=True)
            if rc == 3: print("LIMIT", n, flush=True)
