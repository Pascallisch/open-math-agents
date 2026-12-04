"""Regenerate the complementary-factor certificate from the three search stages."""
import json
from pathlib import Path
from subprocess import run
import sys
from complement_refine import certificate
base=Path(__file__).resolve().parent
run([sys.executable,'-B','complement_check.py','50000','complement-50k.json'],cwd=base,check=True)
run([sys.executable,'-B','complement_refine.py'],cwd=base,check=True)
for q,c in [(44075,5697769),(49175,2122849)]:
    terms=certificate(q,c,12000000)
    assert terms
    (base/f'complement-{q}-large.json').write_text(json.dumps({'q':q,'core':c,'terms':terms})+'\n')
run([sys.executable,'-B','build_complement_evidence.py'],cwd=base,check=True)
