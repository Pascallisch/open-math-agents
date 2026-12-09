import sys, json, time, sympy
sys.path.insert(0,'../local2'); from scan import core
from qsieve import scan, adm
A,s,D,fac=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
mods=[]
for p in sympy.primerange(2,2000):
    k=1
    while p**(k+1)<=2200: k+=1
    mods.append(p**k)
pair=tuple(int(x) for x in sys.argv[1].split(',')); Ks=[int(x) for x in sys.argv[2].split(',')]
TABS=[(m,adm(A,s,6,pair[0],pair[1],m)) for m in mods]
for bx in U[str(list(pair))]:
    if bx['K'] not in Ks: continue
    t=time.time(); n1,n3,h=scan(A,s,D,pair[0],pair[1],6,bx['q'][0],bx['q'][1],mods,tabs=TABS)
    r=dict(pair=pair,K=bx['K'],q=bx['q'],stage1=n1,survivors=n3,hits=h,sec=round(time.time()-t,1))
    print(json.dumps(r),flush=True)
