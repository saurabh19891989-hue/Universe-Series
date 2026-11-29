"""Shared paths and the rig file for the SIMPLE-style face test."""
import json, os
R = "/home/user/Universe-Series"
SCR = "/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad"
S = f"{SCR}/simple"
P = f"{S}/cx/p"            # Codex pictures
RIG = f"{S}/rig"            # prepared 2x pose pictures
K = 2                       # head-canvas supersampling: every landmark in rigs.json is in picture pixels, x K on the canvas
HERE = os.path.dirname(os.path.abspath(__file__))
def load_rigs(): return json.load(open(f"{HERE}/rigs.json"))
RIGS = load_rigs()
