#!/usr/bin/env python3
"""SAMPLE 6 stage A pictures: arm/hand part sheets for the layered rigs, body edits, laugh in-betweens.
usage: s6_jobs.py NAME ... | all      Outputs SCRATCH/cx/s5/<name>.png (same folder as sample 5)."""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
from s5_pictures import STY, CHAR, M
from s5_jobs import GREEN, EDIT
O = B.O; st = STY["B"]
PARTS = ("PARTS SHEET for cut-out animation, on a completely flat uniform pure chroma-key green (#00FF00) background, "
         "every piece separate with wide green gaps, nothing overlapping, nothing touching the frame edge, no shadows, no text. "
         "All pieces drawn at the SAME scale, flat-on, in exactly the style, colours and line weight of the reference character.")
def sleeves(desc): return (f"{PARTS}\nPIECES, left to right, each drawn hanging STRAIGHT DOWN vertically: "
    f"1) the UPPER ARM alone, {desc}, from a rounded shoulder end at the top to a rounded elbow end at the bottom; "
    f"2) the FOREARM alone, same sleeve, from a rounded elbow end at the top to the wrist cuff at the bottom (no hand); "
    f"3) a second upper arm and 4) a second forearm identical to 1 and 2 but mirrored. Rounded joint ends so the pieces can overlap and rotate.")
def hands(desc): return (f"{PARTS}\nEIGHT separate {desc}, in two rows of four, each with a short bit of wrist at the TOP and the fingers "
    "pointing DOWN or as described, all the same size: 1 relaxed open hand, 2 open palm facing up (presenting), 3 index finger "
    "pointing straight down, 4 index finger raised (pointing up, the hand upside-down relative to the wrist), 5 loose fist, "
    "6 thumb out (hitch-hiker), 7 open hand with fingers spread (surprise), 8 hand gently holding a small sheet of paper.")
J, MI, BA = [M["jax"], f"{O}/jax_B.png", f"{O}/J5_cu.png"], [M["mira"], f"{O}/mira_B.png", f"{O}/M5_cu.png"], [M["baron"], f"{O}/BS_sheet.png", f"{O}/BS_cu.png"]
JOBS = {
 "R_jax_sleeves": (f"{st}\nCHARACTER: {CHAR['jax']}\n" + sleeves("in his scuffed burnt-orange flight-jacket sleeve with a dark cuff"), J),
 "R_jax_hands": (f"{st}\nCHARACTER: {CHAR['jax']}\n" + hands("right hands of this man (olive skin, a short orange jacket cuff at the wrist)"), J),
 "R_mira_sleeves": (f"{st}\nCHARACTER: {CHAR['mira']}\n" + sleeves("in her fitted indigo flight-suit sleeve with a tan cuff"), MI),
 "R_mira_hands": (f"{st}\nCHARACTER: {CHAR['mira']}\n" + hands("right hands of this woman (warm brown skin, slender fingers with ink stains, a short indigo cuff)"), MI),
 "R_baron_sleeves": (f"{st}\nCHARACTER: {CHAR['baron']}\n" + sleeves("in his moth-eaten red cavalry-coat sleeve with gold braid at the cuff, over the grey pressure suit"), BA),
 "R_baron_hands": (f"{st}\nCHARACTER: {CHAR['baron']}\n" + hands("right hands of this old man in thin grey pressure-suit gloves, a short red coat cuff with gold braid at the wrist"), BA),
 "JS_laugh1": (EDIT.format(what="the mouth and eyes", desc="the very start of a laugh: a widening grin with the teeth showing, eyes crinkling half shut, head unchanged in place."), [f"{O}/JS_cu.png"]),
 "JS_laugh2": (EDIT.format(what="the mouth, eyes and head tilt", desc="halfway into a big laugh: mouth open laughing, eyes squeezed nearly shut, the head tipped back a little (about one third of a full head-back), shoulders slightly raised."), [f"{O}/JS_cu.png"]),
 "JS_laugh_out": (EDIT.format(what="the mouth and eyes", desc="just after laughing: a big warm open-mouth smile, eyes still crinkled with amusement, head unchanged in place."), [f"{O}/JS_cu.png"]),
 "Jk_elbow_noarm": (EDIT.format(what="ONLY his LEFT arm (the hand-on-hip arm)", desc="remove that arm completely: no arm, no hand on the hip; paint the jacket side and the green background where it was, as if the arm were a separate puppet piece. Everything else pixel-identical."), [f"{O}/Jk_elbow.png"]),
}
if __name__ == "__main__":
    sel = list(JOBS) if sys.argv[1:] == ["all"] else sys.argv[1:]
    B.ALL.update(JOBS)
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(B.run, sel):
            print(n, rc, out.replace("\n", " ")[:200], flush=True)
            if rc == 3: print("LIMIT", n, flush=True)
