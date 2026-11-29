#!/usr/bin/env python3
"""SAMPLE 7 pictures: Jax waist-up stroll (hands in pockets) and over-the-shoulder foreground backs."""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
from s5_pictures import STY, CHAR, M
from s5_jobs import GREEN
O = B.O; st = STY["B"]
JR = [M["jax"], f"{O}/jax_B.png", f"{O}/J5_cu.png"]; MR = [M["mira"], f"{O}/mira_B.png", f"{O}/M5_cu.png"]
J = {
 "J7_stroll": (f"{st}\nCHARACTER: {CHAR['jax']} Exactly the design of reference images 2 and 3.\nFRAMING: waist-up, head about 30% of the frame height, top of hair 6% below the top edge, figure centred, body three-quarters toward the RIGHT, walking toward the right.\nPOSE: an easy confident stroll, both hands in his jacket pockets, shoulders relaxed, chin up, a crooked half-smile, looking ahead to the right. Mouth closed.\n{GREEN}", JR),
 "J7_back": (f"{st}\nCHARACTER: {CHAR['jax']} Exactly the design of reference images 2 and 3.\nFRAMING: OVER-THE-SHOULDER foreground: seen from BEHIND and slightly to his left, only the back of his head (dark curly hair greying at the temples, a little of his ear and stubbled jaw from behind) and his right shoulder in the burnt-orange jacket, filling the LEFT 40% of the frame, cut by the left and bottom edges. The rest of the frame is empty.\n{GREEN}", JR),
 "M7_back": (f"{st}\nCHARACTER: {CHAR['mira']} Exactly the design of reference images 2 and 3.\nFRAMING: OVER-THE-SHOULDER foreground: seen from BEHIND and slightly to her right, only the back of her head (dark hair pulled back, the top of her braid) and her left shoulder in the indigo flight suit with a tan shoulder patch, filling the RIGHT 40% of the frame, cut by the right and bottom edges. The rest of the frame is empty.\n{GREEN}", MR),
}
B.ALL.update(J)
if __name__ == "__main__" and sys.argv[1:] != ["knee"]:
    with cf.ThreadPoolExecutor(3) as ex:
        for n, rc, out in ex.map(B.run, sys.argv[1:] or list(J)): print(n, rc, out[:150].replace("\n", " "), flush=True)
K = {
 "J7_knee": (f"{st}\nCHARACTER: {CHAR['jax']} Exactly the design of reference images 2 and 3.\nFRAMING: from the top of his hair down to mid-thigh (thighs cut by the bottom edge), head about 20% of the frame height, top of hair 6% below the top edge, figure centred, body in side three-quarter view facing the RIGHT, walking toward the right.\nPOSE: upright relaxed stance mid-stride, both arms hanging naturally DOWN at his sides, slightly away from the body so the whole arm and hand are clearly separate from the torso, hands relaxed and open; confident half-smile, mouth closed.\n{GREEN}", JR),
}
K2 = {"J7_knee_noarms": ("Reference image 1 is the approved picture. Make the SAME picture, pixel-identical in head, face, hair, jacket body, harness, trousers, framing and flat green background. Change only: remove BOTH arms completely (no sleeves, no hands): the jacket's torso is shown with the arms missing, the shoulders end in clean rounded sleeve openings as if the arms were separate puppet pieces; paint flat green where the arms were.", [f"{O}/J7_knee.png"])}
B.ALL.update(K); B.ALL.update(K2)
if __name__ == "__main__" and sys.argv[1:] == ["knee"]:
    print(B.run("J7_knee")[:2], flush=True); print(B.run("J7_knee_noarms")[:2], flush=True)
