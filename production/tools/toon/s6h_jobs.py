#!/usr/bin/env python3
"""Face test pass 3: extra drawn in-betweens (Baron's finger rise, Mira's form held from the first drawing and
her tap arm leaving, Jax's second plea). usage: s6h_jobs.py wave1|wave2"""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
import s6f_jobs as F
import s6g_jobs as G
O = B.O
INB = F.INB
HOLD = (" Her right hand HOLDS the paper form by its lower edge in every drawing: the hand and the form move together as one; the "
        "form tilts only a little more than in image 1.")
J = {
 "BG3_h05": (INB.format(f="half") + " " + G.GLOVE, [F.BASE["B"], f"{O}/BG2_h1.png"]),
 "BG3_h15": (INB.format(f="half") + " " + G.GLOVE, [f"{O}/BG2_h1.png", f"{O}/BG2_h2.png"]),
 "BG3_h25": (INB.format(f="half") + " " + G.GLOVE, [f"{O}/BG2_h2.png", f"{O}/BG2_h3.png"]),
 "BG3_h35": (INB.format(f="half") + " " + G.GLOVE, [f"{O}/BG2_h3.png", f"{O}/BG2_finger.png"]),
 "MG3_h1": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, face, hair, costume and framing. "
            "Add only: her right hand, in her own style, skin tone and size, rising into the frame at the bottom left holding the lower edge "
            "of a paper form, the hand fully visible and the form tilted about 30 degrees, at chest height.", [F.BASE["M"]]),
 "MG3_h15": (INB.format(f="half") + HOLD, [f"{O}/MG_h1.png", f"{O}/MG_h2.png"]),
 "MG3_h35": (INB.format(f="half") + HOLD, [f"{O}/MG_h3.png", f"{O}/MG_form.png"]),
 "MG3_tA0": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical (head, face, hair, the form in the same "
             "hand at the same place, framing, flat green background). Change only: her OTHER arm, in its indigo sleeve, hangs down "
             "relaxed at her side, with only the sleeve cuff and the hand visible at the very bottom edge of the frame, the same size "
             "as her other hand.", [f"{O}/MG_form.png"]),
 "JG3_p1": (INB.format(f="half"), [f"{O}/JG_plea.png", f"{O}/JG2_plea2.png"]),
}
W2 = {"JG3_p05": (INB.format(f="half"), [f"{O}/JG_plea.png", f"{O}/JG3_p1.png"]),
      "JG3_p15": (INB.format(f="half"), [f"{O}/JG3_p1.png", f"{O}/JG2_plea2.png"]),
      "MG3_h05": (INB.format(f="half") + HOLD, [f"{O}/MG3_h1.png", f"{O}/MG_h1.png"])}
B.ALL.update(J); B.ALL.update(W2)
if __name__ == "__main__":
    a = sys.argv[1:]
    sel = list(J) if a == ["wave1"] else list(W2) if a == ["wave2"] else a
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(B.run, sel):
            print(n, rc, out.replace("\n", " ")[:100], flush=True)
W3 = {"BG4_e1": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, helmet, face, costume and framing. "
                 "Change only: his right arm (on the left side of the picture) is starting to rise from his side: the red sleeve comes up from "
                 "the bottom-left edge of the frame and the gloved hand is visible low at the bottom left, at about the level of his collar "
                 "ring, relaxed, index finger beginning to extend. " + G.GLOVE, [F.BASE["B"]])}
W4 = {"BG4_e2": (INB.format(f="half") + " " + G.GLOVE, [f"{O}/BG4_e1.png", f"{O}/BG3_h05.png"])}
B.ALL.update(W3); B.ALL.update(W4)
if __name__ == "__main__" and sys.argv[1:] in (["wave3"], ["wave4"]):
    sel = list(W3) if sys.argv[1:] == ["wave3"] else list(W4)
    for n in sel: print(B.run(n)[:2], flush=True)
