"""Cross-check rank-zero curves and enumerate every remaining small prime at each indicated excess."""
from argparse import ArgumentParser
from math import gcd, prod
from pathlib import Path
import json
import subprocess
import sys

# This earlier independently published verifier uses exact coefficients and a
# rational tail bound for the modular L-value at 1.
parser=ArgumentParser()
parser.add_argument('gp')
parser.add_argument('old_arithmetic',type=Path)
args=parser.parse_args()
sys.path.insert(0,str(args.old_arithmetic.resolve()))
from central_value import verify as analytic
from common_order import factor

extras=(10,26,42,58,82,114,130,186,218,226,234)
def sigma(x):
    return prod((p**(e+1)-1)//(p-1) for p,e in factor(x).items())

for E in extras:
    rank=subprocess.run([args.gp,'-qf'],input=f'c=ellinit([0,2,0,{4*(1-E)},8]);print([ellrank(c)[2],elltors(c)[1],ellglobalred(c)[1]]);\n',text=True,capture_output=True,check=True)
    upper,torsion,conductor=json.loads(rank.stdout)
    assert (upper,torsion)==(0,1)
    r,C,length,lb=analytic(E//2,args.gp)
    assert r==E//2
    assert C==conductor and lb>0
    small=0
    hits=[]
    for p in range(3,(E-1)//2+1,2):
        if factor(p)!={p:1}:continue
        Q=p**3;F=1+p+p*p+Q
        for k in range(1,(2*Q+E*p)//F+1):
            twice=k*F-E*p
            if twice<=0 or twice%2:continue
            h=twice//2
            if gcd(h,p)!=1:continue
            assert h<=Q
            small+=1
            if sigma(h)*F==2*h*Q+E:hits.append((h,p))
    assert not hits
    print(E,C,length,lb,small,hits,flush=True)
