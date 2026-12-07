# AE-C18: effective rank-r induction for  a*sigma(K) = (a+1)*K - 1,  omega(K) = r,  every prime of K > FLOOR.
# Primes p_1 < ... < p_r.  p_1..p_{r-1} range over the exponent-free index bound (finite, explicit);
# p_r is free.  At each node, with fixed prefix blocks A_s and free prefix primes J, Lemmas S/O
# (|Lam - T| >= 1/(a A prod(p-1)), Lam != T) bound the weight w = p^(e+1) of the minimal block:
#   (a) Lam(A_s,J) > T : min_J w            <= |J|   a Lam A_s prod_J(p-1)
#   (b) Lam(A_s,J) < T : p_r - 1 <= U = Lam/(T-Lam), and
#                        min_{J+{r}} w      <= (|J|+1) a Lam (q+1)/q A_s prod_J(p-1) U     (q = p_{r-1})
#   x_r <= X known     : min_J w            <= |J|   a I(A_s)(q+1)/q prod_J p/(p-1) A_s X prod_J(p-1)
# Every solution follows one path (take the actual minimiser at each node), so the leaves cover all
# solutions.  At each leaf every prefix exponent is fixed and the last block is solved exactly by the
# last-prime-power lemma (g = (a+1)A - a sigma(A); p = 1 + floor(a sigma(A)/g); sigma(p^(e-1)) = (g-1)/h).
# Usage: c18_induct.py a FLOOR r [nproc]
import sys
from fractions import Fraction as F
from sympy import primerange, isprime
from multiprocessing import Pool
a=int(sys.argv[1]); FLOOR=int(sys.argv[2]); R=int(sys.argv[3]); NP=int(sys.argv[4]) if len(sys.argv)>4 else 1
T=F(a+1,a)
def sig(p,e): return (p**(e+1)-1)//(p-1)
def maxexp(p,W):
    e=-1; v=p
    while v<=W: e+=1; v*=p
    return e
def close(A,sA,q):
    g=(a+1)*A-a*sA
    if g<1: return None
    if g==1:
        p=a*sA+1
        return ('g=1',A,p) if (p>q and isprime(p)) else None
    p=1+(a*sA)//g; h=(a*sA)%g
    if p<=q or h==0 or (g-1)%h: return None
    d=(g-1)//h; s=1; pe=1
    while s<d: pe*=p; s+=pe
    if s!=d or not isprime(p): return None
    pl=pe*p; K=A*pl
    assert a*sA*(s+pl)==(a+1)*K-1
    return (K,A,p,pl)
def run(prefix):
    q=prefix[-1]; st={'leaves':0,'maxe':0,'nodes':0,'signs':[0,0,0],'sols':set(),'emptyL':0}
    def explore(fixed,X,J):
        st['nodes']+=1
        A=1; sA=1
        for p,e in fixed.items(): A*=p**e; sA*=sig(p,e)
        if not J:
            st['leaves']+=1; st['maxe']=max(st['maxe'],max(fixed.values()))
            # empty L: Lam = I(A) != T (A odd if 2 not in K; else largest prime argument) -- checked:
            if F(sA,A)==T: raise SystemExit('Lemma S fails at '+str(fixed))
            st['emptyL']+=1
            c=close(A,sA,q)
            if c: st['sols'].add(c)
            return
        IA=F(sA,A); pj=1; Lam=IA
        for p in J: pj*=p-1; Lam*=F(p,p-1)
        k=len(J); br=[]
        if X is None:
            if Lam==T: raise SystemExit('Lemma S fails')
            if Lam>T:
                st['signs'][0]+=1; W=k*a*Lam*A*pj; br=[(j,W) for j in J]
            else:
                st['signs'][1]+=1; U=Lam/(T-Lam); W=(k+1)*a*Lam*F(q+1,q)*A*pj*U
                br=[(j,W) for j in J]+[('x',W)]
        else:
            st['signs'][2]+=1
            Lp=IA*F(q+1,q)
            for p in J: Lp*=F(p,p-1)
            W=k*a*Lp*A*X*pj; br=[(j,W) for j in J]
        for j,W in br:
            if j=='x': explore(fixed,W/(q+1),J); continue
            for e in range(1,maxexp(j,W)+1):
                f2=dict(fixed); f2[j]=e
                if a*sA*sig(j,e)>=(a+1)*A*j**e: break   # prefix index must stay < T
                explore(f2,X,[p for p in J if p!=j])
    explore({},None,list(prefix))
    return prefix,st
def prefixes():
    ps=list(primerange(FLOOR+1,100000)); eps=F(1,a*(FLOOR+1)**R); out=[]
    def rec(cur,prod):
        left=R-1-len(cur)
        if left==0: out.append(tuple(cur)); return
        for p in ps:
            if cur and p<=cur[-1]: continue
            if prod*F(p,p-1)**(left+1)<=T-eps: break
            if p==ps[-1]: raise SystemExit('prime list too short')
            rec(cur+[p],prod*F(p,p-1))
    rec([],F(1)); return out
if __name__=='__main__':
    P=prefixes(); print(f'a={a} FLOOR={FLOOR} r={R}: {len(P)} prime prefixes of length {R-1}',flush=True)
    tot={'leaves':0,'nodes':0,'signs':[0,0,0],'emptyL':0}; maxe=0; sols=set(); hist={}
    with Pool(NP) as pool:
        for pre,st in pool.imap_unordered(run,P,chunksize=4):
            for k in ('leaves','nodes','emptyL'): tot[k]+=st[k]
            for i in range(3): tot['signs'][i]+=st['signs'][i]
            maxe=max(maxe,st['maxe']); hist[st['maxe']]=hist.get(st['maxe'],0)+1; sols|=st['sols']
    print('nodes',tot['nodes'],'leaves',tot['leaves'],'empty-L leaves closed',tot['emptyL'])
    print('branch signs: Lam>T',tot['signs'][0],' Lam<T',tot['signs'][1],' x_r fixed',tot['signs'][2])
    print('largest prefix exponent on any branch:',maxe,' per-prefix maxima:',dict(sorted(hist.items())))
    print('solutions:',sorted(sols,key=str))
