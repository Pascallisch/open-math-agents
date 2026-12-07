# AE-C19: effective rank-r classification of  a*sigma(K) = (a+1)*K - 1  with every prime of K > FLOOR.
# Extends c18_induct.py to supports where a partial prefix can already reach the index T = (a+1)/a
# (e.g. FLOOR = 104 for a = 104, where 107 * 109 already exceeds T), by interleaving prime choice
# and exponent fixing.  State: fixed blocks A (exponents known), free-exponent primes J, and m primes
# still to be chosen (the last of them is the closing prime p_r).
#  * Prime choice (m >= 2, Lam(A,J) < T): every solution has Lam(A, J + remaining) > T strictly
#    (otherwise Lemma O gives Lam <= T - 1/(a A prod(p-1)) < T - 1/(aK) = I(K) <= Lam), so the next
#    prime p satisfies Lam * (p/(p-1))^m > T: a finite list.  No epsilon is needed.
#  * Exponent fixing (m >= 2, Lam(A,J) > T): case (a) of C18, min_J w <= |J| a Lam A prod_J(p-1),
#    which uses only I(A prod_J p^e) <= I(K) < T and so does not involve the unchosen primes.
#  * m == 1: the C18 induction (cases (a), (b), (c)) and exact closing of every leaf.
# Usage: c19_induct.py a FLOOR r nproc
import sys
from fractions import Fraction as F
from sympy import isprime, nextprime
from multiprocessing import Pool
a=int(sys.argv[1]); FLOOR=int(sys.argv[2]); R=int(sys.argv[3]); NP=int(sys.argv[4]) if len(sys.argv)>4 else 1
T=F(a+1,a)
def sig(p,e): return (p**(e+1)-1)//(p-1)
def maxexp(p,W):
    e=-1; v=p
    while v<=W: e+=1; v*=p
    return e
def AsA(fixed):
    A=1; sA=1
    for p,e in fixed.items(): A*=p**e; sA*=sig(p,e)
    return A,sA
def Lam(fixed,J):
    A,sA=AsA(fixed); L=F(sA,A)
    for p in J: L*=F(p,p-1)
    return L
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
def fix_branches(fixed,J,W):
    A,sA=AsA(fixed)
    for j in J:
        for e in range(1,maxexp(j,W)+1):
            if a*sA*sig(j,e)>=(a+1)*A*j**e: break
            f2=dict(fixed); f2[j]=e
            yield f2,[p for p in J if p!=j]
def prefix_states(fixed,J,m,out,st):
    # m >= 2 primes still to choose
    L=Lam(fixed,J)
    if L==T: raise SystemExit('Lemma S fails (prefix)')
    if L>T:
        st[0]+=1
        A,_=AsA(fixed); pj=1
        for p in J: pj*=p-1
        W=len(J)*a*L*A*pj
        for f2,J2 in fix_branches(fixed,J,W): prefix_states(f2,J2,m,out,st)
        return
    st[1]+=1
    last=max(list(fixed)+J) if (fixed or J) else FLOOR
    p=nextprime(max(last,FLOOR))
    while L*F(p,p-1)**m>T:
        if m-1>=2: prefix_states(fixed,J+[p],m-1,out,st)
        else: out.append((dict(fixed),J+[p]))
        p=nextprime(p)
def run(state):
    fixed0,J0=state; q=max(list(fixed0)+J0)
    st={'leaves':0,'maxe':0,'nodes':0,'signs':[0,0,0],'sols':set()}
    def explore(fixed,X,J):
        st['nodes']+=1
        A,sA=AsA(fixed)
        if not J:
            st['leaves']+=1; st['maxe']=max(st['maxe'],max(fixed.values()))
            if F(sA,A)==T: raise SystemExit('Lemma S fails at '+str(fixed))
            c=close(A,sA,q)
            if c: st['sols'].add(c)
            return
        IA=F(sA,A); pj=1; L=IA
        for p in J: pj*=p-1; L*=F(p,p-1)
        k=len(J); br=[]
        if X is None:
            if L==T: raise SystemExit('Lemma S fails')
            if L>T:
                st['signs'][0]+=1; W=k*a*L*A*pj; br=[(j,W) for j in J]
            else:
                st['signs'][1]+=1; U=L/(T-L); W=(k+1)*a*L*F(q+1,q)*A*pj*U
                br=[(j,W) for j in J]+[('x',W)]
        else:
            st['signs'][2]+=1
            Lp=IA*F(q+1,q)
            for p in J: Lp*=F(p,p-1)
            W=k*a*Lp*A*X*pj; br=[(j,W) for j in J]
        for j,W in br:
            if j=='x': explore(fixed,W/(q+1),J); continue
            for e in range(1,maxexp(j,W)+1):
                if a*sA*sig(j,e)>=(a+1)*A*j**e: break
                f2=dict(fixed); f2[j]=e
                explore(f2,X,[p for p in J if p!=j])
    explore(dict(fixed0),None,list(J0))
    return st
if __name__=='__main__':
    out=[]; pst=[0,0]
    if R==1: raise SystemExit('rank one: (p-a-1)(p^e-1)=0, so p=a+1 only')
    prefix_states({},[],R,out,pst)
    print(f'a={a} FLOOR={FLOOR} r={R}: {len(out)} prefix states (prefix exponent-fixing nodes {pst[0]}, prime-choice nodes {pst[1]})',flush=True)
    tot={'leaves':0,'nodes':0,'signs':[0,0,0]}; maxe=0; sols=set()
    with Pool(NP) as pool:
        for st in pool.imap_unordered(run,out,chunksize=8):
            for k in ('leaves','nodes'): tot[k]+=st[k]
            for i in range(3): tot['signs'][i]+=st['signs'][i]
            maxe=max(maxe,st['maxe']); sols|=st['sols']
    print('nodes',tot['nodes'],'leaves (empty L, closed exactly)',tot['leaves'])
    print('branch signs: Lam>T',tot['signs'][0],' Lam<T',tot['signs'][1],' x_r fixed',tot['signs'][2])
    print('largest prefix exponent on any branch:',maxe)
    print('solutions:',sorted(sols,key=str))
