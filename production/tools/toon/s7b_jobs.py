#!/usr/bin/env python3
"""Sample 7 pass 3 pictures: half-way mouth charts (edits of the existing charts) and Mira's working poses."""
import sys, concurrent.futures as cf
sys.path.insert(0, "/home/user/Universe-Series/production/tools/toon")
import s5b_jobs as B
import s6f_jobs as F
O = B.O
MID = ("Reference image 1 is a 3 by 3 mouth chart for lip-sync animation. Make a NEW 3 by 3 chart that is IDENTICAL in layout, "
       "cell size, crop, face position inside each cell, skin, lighting, lips (same lip shape, thickness, colour and corners), teeth "
       "and drawing style. Only the mouth opening changes: each cell is an IN-BETWEEN speech position, relaxed, never an expression. "
       "Row 1: (1) lips just parting, a thin gap, the edge of the top teeth barely visible (half-way from closed to open); "
       "(2) mouth half-way between medium-open and wide-open; (3) wide-open mouth starting to round (half-way from AH to OH). "
       "Row 2: (4) small rounded mouth closing (half-way from OH to closed); (5) lower lip beginning to tuck toward the top teeth "
       "(half-way from closed to F); (6) lower lip released from the teeth, mouth slightly open (half-way from F to EH). "
       "Row 3: (7) tongue dropping from behind the teeth, mouth medium-open (half-way from L to EH); (8) teeth slightly apart, lips "
       "parted a little more than when the teeth touch (half-way from S to EH); (9) relaxed rest with lips gently closed, EXACTLY "
       "as cell 9 of reference image 1. Flat pure green (#00FF00) background and gaps exactly as in reference image 1. No text.")
J = {
 "FC_mouth2_M": (MID, [f"{O}/FC_mouth_M.png"]),
 "FC_mouth2_J": (MID + " Keep his moustache, nose and stubble exactly as in reference image 1 in every cell.", [f"{O}/FC_mouth_J.png"]),
 "M7_stamp": (F.EDIT.format(d="her right hand (on the left side of the picture) is raised to shoulder height holding a brass-handled rubber stamp, poised to bring it down; the stamp's brass handle and dark rubber base are clearly visible."), [f"{O}/M5_cu.png"]),
 "M7_page": (F.EDIT.format(d="her left hand (on the right side of the picture) holds a single sheet of paper up at chin height beside her face, the sheet tilted as she turns it over."), [f"{O}/M5_cu.png"]),
}
B.ALL.update(J)
if __name__ == "__main__":
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(B.run, sys.argv[1:] or list(J)): print(n, rc, out[:120].replace("\n", " "), flush=True)
