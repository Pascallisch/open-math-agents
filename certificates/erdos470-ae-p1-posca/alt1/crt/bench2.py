import sys, json, time, sympy
sys.path.insert(0,'../local2'); from scan import core
from qsieve import scan, adm
from fastq2 import scan_fast2 as scan_fast
A,s,D,fac=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
mods=[]
for p in sympy.primerange(2,2000):
    k=1
    while p**(k+1)<=2200: k+=1
    mods.append(p**k)
res=[]
for a,c in [(2,3),(3,2)]:
    bx=[b for b in U[str([a,c])] if b['K']==42][0]; lo=bx['q'][0]; hi=lo+(1<<37)-1
    T=[(m,adm(A,s,6,a,c,m)) for m in mods]
    scan_fast(A,s,D,a,c,6,lo,lo+(1<<20),mods,tabs=T)  # JIT warm-up
    tn={(2,3):14.25,(3,2):25.92}[(a,c)]; r0=(None,0)  # numpy timings from bench.json (same slice)
    row=dict(pair=(a,c),slice_log2=37,numpy=dict(sec=round(tn,2),stage1=r0[0],surv=r0[1]))
    for fr in (8,4,2):
        t=time.time(); r=scan_fast(A,s,D,a,c,6,lo,hi,mods,tabs=T,stage1_frac=fr); tf=time.time()-t
        row['fast_frac%d'%fr]=dict(sec=round(tf,2),stage1=r[0],surv=r[1],hits=r[2],speedup=round(tn/tf,1))
    print(json.dumps(row),flush=True); res.append(row)
json.dump(res,open('bench2.json','w'))
