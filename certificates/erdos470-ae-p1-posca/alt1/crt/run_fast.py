"""usage: run_fast.py b a,c Klist|left:KMAX   -> jsonl lines per box (numba v2 fast path, frac 4, 303 prime powers <= 2200)."""
import sys, json, time, sympy
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import boxes_gen
from qsieve import adm
from fastq2 import scan_fast2
b=int(sys.argv[1]); a,c=(int(x) for x in sys.argv[2].split(','))
A,s,D,fac=core(b)
p1=int(sympy.nextprime(s//D)); qmax=2*s//D+2; assert p1>2200
BX={K:(lo,hi) for K,lo,hi in boxes_gen(A,s,D,p1,qmax)}
spec=sys.argv[3]
if spec.startswith('left:'):
    km=int(spec[5:])
    if b==1:
        U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered'][str([a,c])]; Ks=[x['K'] for x in U]
    else:
        import os
        if os.path.exists('../kdiv/run_J_b%d.json'%b):
            L=[x for x in json.load(open('../kdiv/run_J_b%d.json'%b)) if x['pair']==[a,c]][0]; Ks=[x[0] for x in L['left']]
        else:   # b>10: boxes still open after Lemma U (no J run)
            L=[x for x in json.load(open('../kdiv/run_U_b%d.json'%b)) if x['pair']==[a,c]][0]; Ks=L['skipped_boxes']
    Ks=[K for K in Ks if K<=km]
else: Ks=[int(x) for x in spec.split(',')]
mods=[]
for p in sympy.primerange(2,2000):
    k=1
    while p**(k+1)<=2200: k+=1
    mods.append(p**k)
T=[(m,adm(A,s,6,a,c,m)) for m in mods]
for K in Ks:
    lo,hi=BX[K]; t=time.time()
    n1,n3,h=scan_fast2(A,s,D,a,c,6,lo,hi,mods,stage1_frac=4,tabs=T)
    print(json.dumps(dict(b=b,pair=[a,c],K=K,q=[lo,hi],stage1=n1,survivors=n3,hits=h,sec=round(time.time()-t,1))),flush=True)
