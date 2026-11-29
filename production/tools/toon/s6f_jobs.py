#!/usr/bin/env python3
"""SAMPLE 6 stage A2 pictures: one-sheet mouth charts and eye charts per character/angle, and drawn
gesture poses + in-betweens as edits of the approved close-up. usage: s6f_jobs.py wave1|wave2|wave3|NAME..."""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
O = B.O
BASE = {"J": f"{O}/J5_cu.png", "M": f"{O}/M5_cu.png", "B": f"{O}/BS_cu.png"}
WHO = {"J": "the man (keep his stubble exactly)", "M": "the woman", "B": "the old gentleman inside his clear helmet (keep his enormous white moustache exactly; the mouth shows only below/under the moustache)"}
GRID = ("on a flat pure chroma-key green (#00FF00) background, cells separated by clear green gaps, no text, no numbers, no labels. "
        "Every cell shows the SAME close crop of {who} from reference image 1, at the same size, the same three-quarter angle as the "
        "reference, the same skin, the same lighting and exactly the same drawing style and line weight. ")
MOUTH = ("Make a MOUTH CHART for lip-sync animation: a 3 by 3 grid of nine equal cells " + GRID +
         "The crop is the LOWER FACE from just under the eyes down to below the chin (nose, cheeks, mouth, jaw). The lips are IDENTICAL in "
         "every cell (same lip shape, thickness, colour and corners), the teeth are identical, nothing else changes: only the mouth opening "
         "changes, as relaxed SPEECH positions, not expressions (no grin, no kiss, no pout). Row 1: (1) lips closed pressed together (M, B, P); "
         "(2) teeth together with the lips slightly apart (S, T, K); (3) mouth open medium, top teeth showing (EH). Row 2: (4) jaw dropped, "
         "mouth wide open (AH); (5) open and slightly rounded (AW, ER); (6) a SMALL relaxed round opening (OO, W). Row 3: (7) lower lip "
         "tucked under the top teeth (F, V); (8) mouth open with the tongue tip up behind the top teeth (L); (9) relaxed rest, lips gently "
         "closed exactly as in the reference.")
EYES = ("Make an EYE CHART for animation: a 3 by 4 grid (3 rows of 4) of twelve equal cells " + GRID +
        "The crop is the UPPER FACE from the hairline down to the tip of the nose (both eyes, both eyebrows). The eyes are IDENTICAL in every "
        "cell (same eye shape, iris colour, lashes, eyeliner and eyebrow shape); only the eyelids, the gaze and the eyebrow height change. "
        "Row 1: (1) eyes open exactly as in the reference; (2) upper lids three-quarters open; (3) lids half closed; (4) lids nearly closed. "
        "Row 2: (5) eyes fully closed, relaxed; (6) looking to the left; (7) looking to the right; (8) looking down. Row 3: (9) looking up; "
        "(10) eyes wide, both eyebrows raised; (11) narrowed eyes, eyebrows lowered; (12) one eyebrow raised high, sceptical.")
EDIT = ("Reference image 1 is the approved picture. Make the SAME picture: same character, same head position, size and angle, same face "
        "expression, same costume, lighting and flat green background, same framing. Change only this: {d} The hands are drawn in exactly "
        "the character's own style, skin tone and line weight, life-size against the head (a hand is about three quarters of the face height), "
        "connected naturally to the shoulders, fully inside the frame.")
INB = ("Reference image 1 and reference image 2 are two key drawings of the same animated character. Draw the IN-BETWEEN drawing exactly "
       "{f} of the way from image 1 to image 2: the same character, head, face, costume, framing, colours and flat green background as both; "
       "only the arms and hands are part-way through the move (positions interpolated along a natural arc). Same style and line weight.")
KEY = {
 "JG_plea": ("J", "both his hands are raised at chest height in front of him, palms open and turned up, a charming persuasive plea."),
 "MG_form": ("M", "her right hand holds up a paper form at shoulder height beside her face, showing it toward the left; her other hand is down out of frame."),
 "MG_tap": ("M", "her right hand holds up the paper form at shoulder height beside her face, and the index finger of her other hand taps a line on the form."),
 "BG_finger": ("B", "one gloved hand is raised beside his helmet with the index finger pointing straight up: a grand storyteller's gesture."),
}
JOBS = {}
for k in "JMB":
    JOBS[f"FC_mouth_{k}"] = (MOUTH.format(who=WHO[k]), [BASE[k]])
    JOBS[f"FC_eyes_{k}"] = (EYES.format(who=WHO[k]), [BASE[k]])
for n, (k, d) in KEY.items():
    JOBS[n] = (EDIT.format(d=d), [BASE[k]])
# wave 2: halfway in-betweens ; wave 3: quarter and three-quarter
W2 = {"JG_h2": (INB.format(f="half"), [BASE["J"], f"{O}/JG_plea.png"]),
      "MG_h2": (INB.format(f="half"), [BASE["M"], f"{O}/MG_form.png"]),
      "BG_h2": (INB.format(f="half"), [BASE["B"], f"{O}/BG_finger.png"]),
      "MG_t2": (INB.format(f="half"), [f"{O}/MG_form.png", f"{O}/MG_tap.png"])}
W3 = {}
for p, a, key in (("JG", BASE["J"], "JG_plea"), ("MG", BASE["M"], "MG_form"), ("BG", BASE["B"], "BG_finger")):
    W3[f"{p}_h1"] = (INB.format(f="half"), [a, f"{O}/{p}_h2.png"])
    W3[f"{p}_h3"] = (INB.format(f="half"), [f"{O}/{p}_h2.png", f"{O}/{key}.png"])
W4 = {"MG_tap": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical (same head, face, hair, costume, the SAME "
                  "paper form in the same hand at the same place, same framing and flat green background). Change only this: the index finger of "
                  "her OTHER hand comes up and taps a line on the form. That hand is drawn in exactly her own style, skin tone and size.", [f"{O}/MG_form.png"])}
W5 = {"MG_t2": (INB.format(f="half"), [f"{O}/MG_form.png", f"{O}/MG_tap.png"])}
B.ALL.update(JOBS); B.ALL.update(W2); B.ALL.update(W3); B.ALL.update(W4); B.ALL.update(W5)
if __name__ == "__main__":
    a = sys.argv[1:]
    sel = list(JOBS) if a == ["wave1"] else list(W2) if a == ["wave2"] else list(W3) if a == ["wave3"] else a
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(B.run, sel):
            print(n, rc, out.replace("\n", " ")[:160], flush=True)
            if rc == 3: print("LIMIT", n, flush=True)
