"""numba fast path v2. Same tables/CRT/exact test as qsieve. For each stage-1 class C[j], walk t (q = base + C[j] + t*M) with
incremental residues modulo two combined moduli P1, P2 (products of the most-rejecting rest moduli, each <= 2^18; combined
table T_P[x] = AND_m Adm_m[x mod m]), then the remaining moduli by direct % (rarely reached). Exactly the same accept set as
qsieve.scan (a q is kept iff q mod m in Adm_m for every m)."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS','1')
import numpy as np, math, numba
from qsieve import adm, crt_classes, exactR
@numba.njit(cache=True)
def kernel2(C, M, q0, q1, P1, T1, s1, b1, P2, T2, s2, b2, mods, bm, offs, tab, out, cap):
    n1=0; n=0
    for j in range(C.shape[0]):
        c=C[j]
        ta=(q0-c+M-1)//M if q0>c else 0
        tb=(q1-c)//M
        if tb<ta: continue
        n1+=tb-ta+1
        off=c+ta*M
        r1=(off+b1)%P1; r2=(off+b2)%P2
        for t in range(ta,tb+1):
            if T1[r1] and T2[r2]:
                ok=True
                for i in range(mods.shape[0]):
                    if not tab[offs[i]+(off+bm[i])%mods[i]]:
                        ok=False; break
                if ok:
                    if n<cap: out[n]=off
                    n+=1
            off+=M; r1+=s1
            if r1>=P1: r1-=P1
            r2+=s2
            if r2>=P2: r2-=P2
    return n1,n
def combo(tl):
    P=1
    for m,_ in tl: P*=m
    x=np.arange(P,dtype=np.int64); T=np.ones(P,dtype=np.bool_)
    for m,t in tl: T&=t[x%m]
    return P,T
def scan_fast2(A,s,D,a,c,d,lo,hi,mods,stage1_frac=2,tabs=None,cmax=1<<18,cchunk=1<<14,max_classes=1<<23):
    tabs=list(tabs) if tabs is not None else [(m,adm(A,s,d,a,c,m)) for m in mods]
    for m,t in tabs:
        if t.sum()==0: return (0,0,'OBSTRUCTED_mod_%d'%m)
    W=hi-lo+1
    srt=sorted(tabs,key=lambda t: math.log(max(t[1].mean(),1e-12))/math.log(t[0]))
    M1=[];P=1
    ncls=1
    for m,t in srt:
        k=int(t.sum())
        if P*m<=max(1,W>>stage1_frac) and ncls*k<=max_classes: M1.append((m,t)); P*=m; ncls*=k   # RAM cap (OOM fix)
    used={m for m,_ in M1}
    rest=sorted([(m,t) for m,t in tabs if m not in used],key=lambda x: math.log(max(x[1].mean(),1e-12))/math.log(x[0]))
    g1=[];p=1
    for m,t in rest:
        if p*m<=cmax: g1.append((m,t)); p*=m
    r2l=[x for x in rest if x not in g1]; g2=[];p=1
    for m,t in r2l:
        if p*m<=cmax: g2.append((m,t)); p*=m
    rr=[x for x in r2l if x not in g2]
    rr.sort(key=lambda x: x[1].mean())
    P1,T1=combo(g1) if g1 else (1,np.ones(1,np.bool_)); P2,T2=combo(g2) if g2 else (1,np.ones(1,np.bool_))
    C,M=crt_classes(M1) if M1 else (np.array([0],dtype=np.int64),1)
    base=lo-(lo%M)
    mods_a=np.array([m for m,_ in rr],dtype=np.int64); bm=np.array([base%m for m,_ in rr],dtype=np.int64)
    offs=np.zeros(len(rr),dtype=np.int64); acc=0
    for i,(m,_) in enumerate(rr): offs[i]=acc; acc+=m
    tab=np.concatenate([t.astype(np.bool_) for _,t in rr]) if rr else np.zeros(1,np.bool_)
    cap=1<<16; out=np.zeros(cap,dtype=np.int64)
    q0=lo-base; q1=hi-base; N1=0; surv=[]
    for j0 in range(0,len(C),cchunk):
        n1,n=kernel2(C[j0:j0+cchunk],M,q0,q1,P1,T1,M%P1,base%P1,P2,T2,M%P2,base%P2,mods_a,bm,offs,tab,out,cap)
        N1+=n1
        if n>cap: raise RuntimeError('survivor overflow')
        surv.extend(base+int(x) for x in out[:n])
    hits=[]
    for q in surv:
        R=exactR(A,s,D,a,c,d,q)
        if R is not None: hits.append((q,R))
    return N1,len(surv),hits
