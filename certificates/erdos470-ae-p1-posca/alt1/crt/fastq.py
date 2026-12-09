"""numba fast path for qsieve.scan: identical admissibility tables (qsieve.adm), CRT stage-1 classes (qsieve.crt_classes) and
exact test (qsieve.exactR); only the stage-2 filter loop is compiled. Rest moduli ordered by admissible ratio (most rejecting first)."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS','1')
import numpy as np, math, numba
from qsieve import adm, crt_classes, exactR
@numba.njit(cache=True)
def kernel(C, M, t0, t1, q0, q1, mods, bm, offs, tab, out, cap):
    n1=0; n=0
    for t in range(t0,t1):
        b=t*M
        for j in range(C.shape[0]):
            off=b+C[j]
            if off<q0 or off>q1: continue
            n1+=1
            ok=True
            for i in range(mods.shape[0]):
                m=mods[i]
                if not tab[offs[i]+(off+bm[i])%m]:
                    ok=False; break
            if ok:
                if n<cap: out[n]=off
                n+=1
    return n1,n
def prep(A,s,a,c,d,mods,tabs=None):
    return list(tabs) if tabs is not None else [(m,adm(A,s,d,a,c,m)) for m in mods]
def scan_fast(A,s,D,a,c,d,lo,hi,mods,stage1_frac=8,tabs=None,tchunk=1<<16):
    tabs=prep(A,s,a,c,d,mods,tabs)
    for m,t in tabs:
        if t.sum()==0: return (0,0,'OBSTRUCTED_mod_%d'%m)
    W=hi-lo+1
    srt=sorted(tabs,key=lambda t: math.log(max(t[1].mean(),1e-12))/math.log(t[0]))
    M1=[];P=1
    for m,t in srt:
        if P*m<=max(1,W>>stage1_frac): M1.append((m,t)); P*=m
    used={m for m,_ in M1}
    rest=sorted([(m,t) for m,t in tabs if m not in used],key=lambda x: x[1].mean())
    C,M=crt_classes(M1) if M1 else (np.array([0],dtype=np.int64),1)
    base=lo-(lo%M)
    mods_a=np.array([m for m,_ in rest],dtype=np.int64); bm=np.array([base%m for m,_ in rest],dtype=np.int64)
    offs=np.zeros(len(rest),dtype=np.int64); acc=0
    for i,(m,_) in enumerate(rest): offs[i]=acc; acc+=m
    tab=np.concatenate([t.astype(np.bool_) for _,t in rest]) if rest else np.zeros(1,np.bool_)
    cap=1<<16; out=np.zeros(cap,dtype=np.int64)
    q0=lo-base; q1=hi-base; T=(hi-base)//M+1
    N1=0; surv=[]
    for t0 in range(0,T,tchunk):
        n1,n=kernel(C,M,t0,min(T,t0+tchunk),q0,q1,mods_a,bm,offs,tab,out,cap)
        N1+=n1
        if n>cap: raise RuntimeError('survivor overflow')
        surv.extend(base+int(x) for x in out[:n])
    hits=[]
    for q in surv:
        R=exactR(A,s,D,a,c,d,q)
        if R is not None: hits.append((q,R))
    return N1,len(surv),hits
