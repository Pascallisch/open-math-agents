"""Check the shipped factorizations, subset-sum certificates and bounds using PARI/GP."""
import argparse
import ast
import json
import subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--gp',default='gp');args=p.parse_args()
code=(root/'replay.gp').read_text()
def append(name,data):
    global code
    code+='\n'+name+'('+json.dumps(data,separators=(',',':'))+')'
for c in json.loads((root/'square-controls.json').read_text()):
    append('verify_control',[c['input'],c['output'],int(c['twelfth']),int(c['minimum_deletion_deficiency']>0)])
sums=json.loads((root/'seven-sums.json').read_text())+[json.loads((root/'prime-kernel-sum.json').read_text())]
for c in sums:append('decode',[c['powers'],c['differences']])
for line in (root/'orient.txt').read_text().splitlines():
    c=ast.literal_eval(line);append('orientcheck',[c['inputs'],int(c['fixed']==2)])
run=subprocess.run([args.gp,'-fq'],input=code+'\n',text=True,capture_output=True,check=True)
if run.stderr:raise RuntimeError(run.stderr)
assert len(run.stdout.splitlines())==9
print(run.stdout,end='')
