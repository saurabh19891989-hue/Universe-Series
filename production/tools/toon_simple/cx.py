#!/usr/bin/env python3
"""Codex picture wrapper for the SIMPLE style: reuses production/tools/look/codex_image.py unchanged,
but works in SCRATCH/simple/cx/<job>/ and logs to SCRATCH/simple/usage-log.json (own log, so two builders
never write the same file). Same arguments as codex_image.py. Exit 3 = usage limit."""
import os, sys
from pathlib import Path
S = Path("/tmp/claude-0/-home-user-Universe-Series/3757f133-43aa-510b-bfaf-b45b089ed136/scratchpad/simple")
sys.path.insert(0, "/home/user/Universe-Series/production/tools/look")
os.environ.pop("OPENAI_API_KEY", None)
import codex_image as C
C.SCRATCH = S / "cx"
C.LOG = S / "usage-log.json"
if __name__ == "__main__":
    C.main()
