"""Cofactor sieve for exact precursors A V - B sigma(V) = 1 (C2-B, checkpoint 22).
Every V = m q^a with q the largest prime (any exponent a) has its last block forced by m:
  Y = B sigma(m), d = A m - Y > 0, q = floor(Y/d)+1, (Y mod d) sigma(q^(a-1)) = d-1.
We sieve sigma over all odd admissible m in [1, MMAX] (any omega, any exponents) and
emit every m for which the forced block is arithmetically consistent; candidates are then
verified exactly (q prime, q > P(m), q admissible, identity).  q is unbounded.
usage: python3 cofsieve.py A B MMAX badprimes(comma) nproc"""
import sys, numpy as np
from multiprocessing import Pool
from sympy import isprime, factorint
A,B,MMAX=int(sys.argv[1]),int(sys.argv[2]),int(float(sys.argv[3]))
BAD=[int(x) for x in sys.argv[4].split(',')]; NPROC=int(sys.argv[5])
SEG=10**7
lim=int(MMAX**0.5)+2
sv=np.ones(lim+1,bool);sv[:2]=False
for i in range(2,int(lim**0.5)+1):
    if sv[i]:sv[i*i::i]=False
PR=[int(p) for p in np.nonzero(sv)[0] if p>2]
def seg(lo):
    hi=min(lo+SEG,MMAX+1)
    if lo%2==0:lo+=1
    n=np.arange(lo,hi,2,dtype=np.int64)
    if n.size==0:return (0,[])
    rem=n.copy();sig=np.ones_like(n);mp=np.ones_like(n)
    for p in PR:
        if p*p>hi-1 and p>hi-1:break
        # n[i]=lo+2i ; need lo+2i = 0 mod p -> i = ((-lo)*inv2) mod p
        i0=((-lo)*pow(2,-1,p))%p
        if i0>=n.size:continue
        idx=np.arange(i0,n.size,p)
        mp[idx]=p
        pk=p;sprev=1;scur=1+p;k=1
        while True:
            rem[idx]//=p
            if k==1:sig[idx]*=scur
            else:sig[idx]=sig[idx]//sprev*scur
            if pk>(hi-1)//p:break
            pk*=p
            sub=idx[(n[idx]%pk)==0]
            if sub.size==0:break
            idx=sub;k+=1;sprev=scur;scur=scur*p+1
    big=rem>1
    sig[big]*=(rem[big]+1);mp[big]=rem[big]
    ok=np.ones(n.size,bool)
    for b in BAD:ok&=(n%b)!=0
    Y=B*sig;d=A*n-Y
    ok&=d>0
    n,Y,d,mp=n[ok],Y[ok],d[ok],mp[ok];npos=int(n.size)
    q=Y//d+1;r=Y%d
    c1=r==d-1
    rr=np.where(r>0,r,1)
    c2=(r>0)&(((d-1)%rr)==0)&(((d-1)//rr)>=q+1)
    c=(c1|c2)&(q>mp)
    return (npos,[(int(a),int(b),int(e)) for a,b,e in zip(n[c],Y[c],d[c])])
if __name__=='__main__':
    los=list(range(0,MMAX+1,SEG))
    with Pool(NPROC) as P:res=P.map(seg,los,chunksize=1)
    npos=sum(r[0] for r in res);cands=[x for r in res for x in r[1]]
    sols=[]
    for m,Y,d in cands:
        q=Y//d+1;r=Y%d
        if not isprime(q) or any(q==b for b in BAD) or m%q==0:continue
        if d==1:
            sols.append((m,q,'any'));continue
        if r==d-1:a=1
        else:
            S=(d-1)//r;a=1;s=1
            while s<S:s=s*q+1;a+=1
            if s!=S:continue
        fm=factorint(m)
        if fm and max(fm)>=q:continue
        sm=1
        for p,e in fm.items():sm*=(p**(e+1)-1)//(p-1)
        if A*m*q**a-B*sm*((q**(a+1)-1)//(q-1))==1:sols.append((m,q,a))
    print('A,B=',A,B,'cofactors m<=',MMAX,'odd, coprime to',BAD,': cofactors with d>0',npos,' consistent forced blocks',len(cands),' solutions',len(sols))
    for s in sols:print('SOLUTION m=%d q=%d a=%s'%s)
