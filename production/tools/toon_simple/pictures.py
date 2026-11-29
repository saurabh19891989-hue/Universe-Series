#!/usr/bin/env python3
"""SIMPLE-style pictures (Codex CLI, at most 4 at once). Every prompt lives here.
usage: pictures.py NAME [NAME ...] | wave1 | wave2 | wave3 | wave4
Outputs SCRATCH/simple/cx/p/<name>.png. Exit code 3 from the wrapper = usage limit: printed as LIMIT and the
batch stops starting new jobs.
Rig plan: design sheet -> one waist-up base picture with face -> the same picture with eyes/brows/mouth REMOVED
(flat skin; this is the canonical rig head) -> gesture drawings as edits of the blank base (only the arms change).
"""
import subprocess, sys, concurrent.futures as cf, os, threading, shutil
R = "/home/user/Universe-Series"
S = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
CXW = f"{R}/production/tools/toon_simple/cx.py"
O = f"{S}/simple/cx/p"
S5 = f"{S}/cx/s5"
MASTER = {c: f"{R}/assets/characters/{c}/master.jpg" for c in ("jax", "mira", "baron")}
VARB = {"jax": f"{S5}/jax_B.png", "mira": f"{S5}/mira_B.png", "baron": f"{S5}/baron_B.png"}

STY = ("STYLE: an original hand-drawn 2D television action-adventure cartoon design of our own: bold clean black ink "
       "outlines of even weight, flat solid colour fills with exactly ONE hard-edged cel shadow tone per colour, no "
       "gradients, no soft shading, no airbrush, no texture, no painted highlights, no hatching; simplified angular planes "
       "on the face, very few interior lines, strong clear heroic silhouette, confident proportions, bright saturated "
       "colour. Not photoreal, not 3D, not painterly, not a sketch. No text, no logos, no labels.")
FACE = ("FACE BUILT FOR ANIMATION: the face is flat skin colour with at most one hard-edged shadow shape at the side; "
        "eyes, brows and mouth are a few clean separate shapes; no stubble dots, no lip shading or lip gloss, no blush, "
        "no wrinkle lines around the mouth or eyes, no soft gradients anywhere on the face.")
HOT = ("Strikingly attractive and charismatic, film-star appeal carried by the face, hair, posture and styling; tasteful, "
       "fully clothed in the costume, nothing revealing.")
CHAR = {
 "jax": ("Jax Vale, the same man as the reference images, kept recognisable: Mediterranean Greek man, late 30s, olive skin, "
         "dark curly hair with a little grey at the temples, strong jaw; his stubble is drawn as ONE flat slightly darker "
         "jaw-and-chin tone with a clean hard edge (no dots); crooked confident half-smile, warm brown eyes; scuffed "
         "burnt-orange flight jacket with chest pockets and patches over a grey t-shirt, dark harness straps, dark brown "
         "trousers, heavy brown boots. " + HOT),
 "mira": ("Dr Mira Sen, the same woman as the reference images, kept recognisable: Bengali Indian woman aged 32 (young), "
          "strikingly beautiful, warm brown skin, large dark eyes with a small winged liner, a small beauty mark on her left "
          "cheekbone, small gold hoop earrings, dark wavy hair pulled back into a long thick braid over her right shoulder; "
          "fitted indigo flight suit with tan-gold shoulder patches and a brown belt, a brass loupe on a chain round her "
          "neck, dark boots. " + HOT),
 "baron": ("Baron Munchausen, the same old gentleman as the reference images, kept recognisable: German man in his 70s, tall "
           "and thin, an ENORMOUS white moustache that sweeps out past his cheeks and completely covers his mouth, bushy "
           "white eyebrows, twinkling pale blue eyes, a big round rosy nose, white hair tied back in a pigtail with a small "
           "black bow, black tricorn hat with gold edging; moth-eaten red 18th-century cavalry coat with brass buttons, gold "
           "epaulettes and gold frogging over a patched grey pressure suit with a metal neck ring; thin pale grey-white "
           "gloves with gold cuffs. Grand theatrical posture, funny and lovable, a magnificent old show-off."),
}
REFNOTE = "Reference images: 1 = the locked character (identity), 2 = the current design (costume and colours)."
SHEET = ("CHARACTER DESIGN SHEET on a plain flat light grey background: on the LEFT a full-body drawing standing in a relaxed "
         "confident pose, body turned slightly toward the right, whole figure from hair to boots inside the frame; on the "
         "RIGHT a large head-and-shoulders close-up of the same character, facing the viewer almost straight on (a slight "
         "turn), closed-mouth smile. Same costume and colours in both drawings.")
GREEN = ("BACKGROUND: completely flat uniform pure chroma-key green (#00FF00), no shadow on the background, no floor, no "
         "other objects, nothing green on the character.")
MED = ("FRAMING: waist-up medium shot, the figure centred, top of the hair (or hat) about 5% below the top edge, cut at the "
       "belt by the bottom edge; the head (hair top to chin) about 36% of the frame height. Facing the viewer almost straight "
       "on, only a slight turn, looking just past the camera. Shoulders level. Arms relaxed and hanging down at the sides, "
       "hands below the frame. Calm closed mouth, neutral pleasant expression, both eyes open.")
HELMET = ("He wears a perfectly clear round glass bubble helmet over his whole head, sitting on the metal neck ring; the glass is "
          "shown only by a thin clean outline and two small white glints at the upper LEFT edge of the bubble, nothing on "
          "the glass in front of his face; his black tricorn hat is strapped on TOP of the bubble with a brown leather strap.")
BLANK = ("EDIT of reference image 1: reproduce it EXACTLY, pixel for pixel the same drawing, framing, size, position, colours "
         "and line work, with ONE change: remove the EYES, the EYEBROWS and the MOUTH completely, and fill those places with "
         "the same flat skin colour as the surrounding face, so the face is blank smooth flat skin there (like a mannequin "
         "ready for separate eye and mouth pieces). KEEP the nose, ears, hair, jaw line, chin, face outline and everything "
         "else exactly as they are. {extra}No new lines, no shading where the features were.")
GEST = ("EDIT of reference image 1: reproduce it EXACTLY - same character, same head and face (blank, with no eyes, brows "
        "or mouth, exactly as in reference 1), same head position and size, same body, costume, colours, line work and "
        "framing, same flat pure green background - and change ONLY THE ARMS AND HANDS as follows: {pose} Hands drawn in "
        "the same flat cartoon style with clean ink lines, anatomically correct, {fingers}. Nothing in front of the face or "
        "neck. Hands fully inside the frame.")
FING = {"jax": "five fingers on each hand (thumb plus four), olive skin",
        "mira": "five slender fingers on each hand (thumb plus four), warm brown skin",
        "baron": "five fingers on each hand (thumb plus four) in thin pale grey-white gloves with gold cuffs"}

JOBS = {}
for c in CHAR:
    JOBS[f"{c}_sheet"] = (f"{STY}\n{FACE}\nCHARACTER: {CHAR[c]}\n{SHEET}", [MASTER[c], VARB[c]], REFNOTE)
JOBS["hall"] = (STY.replace("character design", "background painting") +
    "\nSCENE: an original background for the same cartoon: the bright, colourful customs hall of a small lunar spaceport, "
    "seen straight on at standing eye level, no people. Clean flat shapes with one hard shadow tone: warm cream and "
    "teal panelled walls, brass trim and rivets drawn as simple shapes, a few round warm wall lamps, a teal-and-cream "
    "chequered floor, a long brass-topped customs counter crossing the lower third of the picture, a rubber-stamp stand "
    "and a neat stack of blank forms on it, a hanging brass clock with no numbers. Behind the counter a LARGE wide "
    "rectangular window filling most of the upper-centre wall, the glass filled with PURE SOLID BLACK (#000000) "
    "edge to edge, nothing drawn in it (a video will be placed there). No text, no signs with words, no logos.",
    [f"{S5}/S5_wide2.png"], "Reference image 1 = the layout of this place (redraw it in the new flat style).")

def wave2():
    for c in CHAR:
        refs = [f"{O}/{c}_sheet.png", MASTER[c]]
        extra = HELMET if c == "baron" else ""
        JOBS[f"{c}_med"] = (f"{STY}\n{FACE}\nCHARACTER: {CHAR[c]} {extra}\nExactly the design of reference image 1 "
                            f"(same face, hair, colours, costume, line style).\n{MED}\n{GREEN}", refs,
                            "Reference image 1 = the approved design in this exact style; 2 = identity.")
def wave3():
    for c in CHAR:
        ex = {"baron": "KEEP his huge white moustache exactly as it is (it covers where the mouth was); keep the bubble helmet and hat. ",
              "jax": "Keep his flat darker jaw-and-chin stubble tone exactly as it is, just with no mouth line on it. ",
              "mira": "Keep her beauty mark, earrings and hair exactly. "}[c]
        JOBS[f"{c}_blank"] = (STY + "\n" + BLANK.format(extra=ex) + "\n" + GREEN, [f"{O}/{c}_med.png"],
                              "Reference image 1 = the picture to reproduce.")
POSES = {
 # Mira: the customs form rises from low to chest height in her LEFT hand (screen right), then her RIGHT index finger taps it
 "mira_g1": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form (a blank sheet with a few "
             "grey lines, no words) low at her waist, just inside the bottom edge; her other arm hangs relaxed."),
 "mira_g2": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form (blank sheet, a few grey lines, "
             "no words) halfway up, at the height of her lower ribs, slightly forward; her other arm hangs relaxed."),
 "mira_g3": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form (blank sheet, a few grey lines, "
             "no words) up at chest height beside her shoulder, the sheet facing the viewer, slightly tilted; her other arm hangs relaxed."),
 "mira_g4": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form (blank sheet, a few grey lines, "
             "no words) up at chest height beside her shoulder, the sheet facing the viewer; her RIGHT hand has come up and its "
             "index finger is pointing at the sheet, about a finger's width away from it, other fingers curled."),
 "mira_g5": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form (blank sheet, a few grey lines, "
             "no words) up at chest height beside her shoulder, the sheet facing the viewer; her RIGHT index finger is pressed "
             "firmly onto the middle of the sheet (tapping it), other fingers curled."),
 "mira_g6": ("mira", "her LEFT hand (on the right of the picture) holds a small white customs form up at chest height beside her "
             "shoulder; her RIGHT hand is rising toward it, halfway up from her side, at waist height, fingers loosely curled, index finger starting to extend."),
 # Jax: open-palm plea, hands rise from below into an open-palm presenting gesture
 "jax_g1": ("jax", "both hands are coming up from below: forearms rising, hands at the bottom edge at belt height, palms starting to turn up."),
 "jax_g2": ("jax", "both hands are halfway up, at the height of his lower ribs, elbows bent, palms turning up and open, fingers relaxed."),
 "jax_g3": ("jax", "a pleading open-palm gesture: both forearms forward at chest height, both palms turned UP and open toward the "
            "viewer, fingers slightly spread, elbows close to his sides, a charming 'come on, be reasonable' plea."),
 "jax_g4": ("jax", "an emphatic open-palm gesture: both hands pushed a little further forward and wider apart than a calm plea, at chest "
            "height, palms UP and open, fingers spread, shoulders slightly raised in a shrug."),
 # Baron: gloved right index finger raised beside his face
 "baron_g1": ("baron", "his RIGHT arm (on the left of the picture) is starting to rise: the gloved hand at the bottom edge at belt "
              "height, index finger beginning to extend; the other arm hangs relaxed."),
 "baron_g2": ("baron", "his RIGHT arm (on the left of the picture) is halfway up: elbow bent, the gloved hand at chest height, index "
              "finger extending upward, other fingers curled; the other arm hangs relaxed."),
 "baron_g3": ("baron", "his RIGHT arm (on the left of the picture) is raised: elbow bent, the gloved hand at shoulder height beside "
              "(not in front of) the bubble helmet, index finger pointing straight UP in a grand 'one moment!' gesture, other "
              "fingers curled, thumb over them; the other arm hangs relaxed."),
}
# in-betweens and consistency redraws (wave 5): edits of an existing drawing, with the other key as reference 3
INB = ("EDIT of reference image 1: reproduce it EXACTLY - same character, same blank head (no eyes, brows or mouth), same "
       "head position and size, same body, costume, colours, line work and framing, same flat pure green background - and "
       "change ONLY THE ARMS AND HANDS: {pose} Hands in the same flat cartoon style with clean ink lines, {fingers}. Nothing in "
       "front of the face or neck. Hands fully inside the frame.")
WAVE5 = {
 "mira_g3b": ("mira", "mira_g4", "mira_g3", "her RIGHT arm (on the left of the picture) now hangs relaxed down at her side exactly as in "
              "reference image 3; her LEFT hand still holds the same white form at chest height exactly as in reference image 1 (same "
              "form, same size, same position)."),
 "mira_g6b": ("mira", "mira_g4", "mira_g3", "her RIGHT hand is halfway between hanging at her side (reference image 3) and pointing at "
              "the form (reference image 1): forearm rising at waist height, index finger starting to extend toward the form; her LEFT "
              "hand still holds the same white form exactly as in reference image 1."),
 "jax_g35": ("jax", "jax_g3", "jax_g4", "the exact halfway drawing between reference image 1 (calm open-palm plea, hands close at "
             "chest height) and reference image 3 (hands pushed wide apart, palms up, shoulders shrugging): both hands halfway between "
             "those two positions, palms up and open."),
 "baron_g15": ("baron", "baron_g1", "baron_g2", "the exact halfway drawing between reference image 1 (his right hand low at his belt) and "
               "reference image 3 (gloved index finger raised at chest height): his right forearm rising, the gloved hand at the height "
               "of his lowest coat buttons, index finger turning upward; the other hand exactly as in reference image 3."),
 "baron_g25": ("baron", "baron_g2", "baron_g3", "the exact halfway drawing between reference image 1 (finger raised at chest height) and "
               "reference image 3 (finger raised high beside the bubble helmet): the gloved hand at the height of his epaulette, index "
               "finger pointing up; the other hand exactly as in reference image 3."),
}
WAVE5["mira_g5b"] = ("mira", "mira_g4", "mira_g5", "her RIGHT index finger now presses onto the middle of the form (tapping it), "
              "the pointing hand moved only a finger's length from where it is in reference image 1; the form and her LEFT hand stay EXACTLY "
              "where they are in reference image 1 (same size, same position, same angle).")
WAVE5["mira_g4b"] = ("mira", "mira_g5b", "mira_g4", "her RIGHT index finger is lifted just off the form - a small gap of about "
              "one finger's width between the fingertip and the sheet, the hand moved back toward her by that much and nothing else; the "
              "brown shoulder strap, the form and her LEFT hand stay EXACTLY as in reference image 1.")
WAVE5["mira_g2b"] = ("mira", "mira_g3b", "mira_g2", "her LEFT hand holds the SAME white form (same size and design as reference image 1) "
              "lower down, at the height of her belt, tilted slightly toward the viewer, as in reference image 3; her RIGHT arm hangs relaxed "
              "exactly as in reference image 1.")
WAVE5["mira_g25b"] = ("mira", "mira_g3b", "mira_g2", "her LEFT hand holds the SAME white form (same size and design as reference image 1) "
              "halfway between belt height and where it is in reference image 1: at the height of her lower ribs; her RIGHT arm hangs "
              "relaxed exactly as in reference image 1.")
def wave5():
    for n, (c, base, other, pose) in WAVE5.items():
        JOBS[n] = (STY + "\n" + INB.format(pose=pose, fingers=FING[c]) + "\n" + GREEN,
                   [f"{O}/{base}.png", f"{O}/{c}_sheet.png", f"{O}/{other}.png"],
                   "Reference image 1 = the picture to reproduce; 2 = the character design; 3 = the other key pose.")
def wave4():
    for n, (c, pose) in POSES.items():
        JOBS[n] = (STY + "\n" + GEST.format(pose=pose, fingers=FING[c]) + "\n" + GREEN,
                   [f"{O}/{c}_blank.png", f"{O}/{c}_sheet.png"],
                   "Reference image 1 = the picture to reproduce; 2 = the character design (hands, gloves, sleeves).")
WAVES = {"wave1": lambda: [k for k in JOBS], "wave2": lambda: (wave2(), [f"{c}_med" for c in CHAR])[1],
         "wave3": lambda: (wave3(), [f"{c}_blank" for c in CHAR])[1], "wave4": lambda: (wave4(), list(POSES))[1],
         "wave5": lambda: (wave5(), list(WAVE5))[1]}
STOP = threading.Event()
def run(n):
    if STOP.is_set(): return n, -1, "skipped after limit"
    b, refs, note = JOBS[n]
    # one job folder per picture: the wrapper copies references to refN.png in the job folder, so a shared
    # folder lets parallel jobs overwrite each other's references (seen on the first blank wave)
    cmd = ["python3", CXW, f"j/{n}", n, b, "--no-style", "--purpose", "simple-style face test", "--ref-note", note]
    for r in refs: cmd += ["-i", r]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode == 3: STOP.set()
    src = f"{S}/simple/cx/j/{n}/{n}.png"
    if os.path.exists(src): os.makedirs(O, exist_ok=True); shutil.copy(src, f"{O}/{n}.png")
    return n, p.returncode, (p.stdout or p.stderr)[-400:]
if __name__ == "__main__":
    wave2(); wave3(); wave4(); wave5()
    sel = []
    for a in sys.argv[1:]: sel += WAVES[a]() if a in WAVES else [a]
    if sys.argv[1:] == ["wave1"]: sel = [k for k in sel if k.endswith("_sheet") or k == "hall"]
    with cf.ThreadPoolExecutor(4) as ex:
        for n, rc, out in ex.map(run, sel):
            print(n, rc, out.replace("\n", " ")[-300:], flush=True)
            if rc == 3: print("LIMIT", n, flush=True)
