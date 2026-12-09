"""Local obstruction scan for all open (b,pair), b<=40. F(q,R)=2A q^a R^c - s σ(q^a) σ(R^c) - 6, q,R units mod m (q,R primes >= p1 > every m used).
 path G (generic, m<=729 or prime<=400): exhaustive numpy over (q mod m, R mod m).
 path S (p^k | A exactly-or-less, p>=5): then 2A q^aR^c ≡ 0, need s σ(q^a)σ(R^c) ≡ -6 mod p^k.  If p|s: obstructed (σσ s ≡0 ≢ -6).
   else c0=-6/s unit; obstructed iff no unit x in S_a={σ(q^a)} with c0/x in S_c (non-units x can't help since product must be a unit)."""
import numpy as np, json, sys
from math import gcd
from multiprocessing import Pool
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
X=88494327859513
def sig(p,e): return (p**(e+1)-1)//(p-1)
def core(b):
    A=X**b; s=sig(X,b)
    for p,e in V: A*=p**e; s*=sig(p,e)
    return A,s,2*A-s, V+[(X,b)]
def primes(n):
    z=np.ones(n+1,bool); z[:2]=False
    for i in range(2,int(n**.5)+1):
        if z[i]: z[i*i::i]=False
    return [int(t) for t in np.nonzero(z)[0]]
GEN=primes(400)+[4,8,16,32,64,9,27,81,243,729,25,125,625,49,343,121,169,289,361]
def sgv(r,e,m):
    out=np.zeros_like(r); t=np.ones_like(r)
    for _ in range(e+1): out=(out+t)%m; t=(t*r)%m
    return out
def pwv(r,e,m):
    out=np.ones_like(r)
    for _ in range(e): out=(out*r)%m
    return out
def gen_obs(A,s,d,a,c,m):
    r=np.arange(m,dtype=np.int64); u=np.array([gcd(int(t),m)==1 for t in r]); r=r[u]
    F=(np.outer((2*A%m)*pwv(r,a,m)%m,pwv(r,c,m))%m - np.outer((s%m)*sgv(r,a,m)%m,sgv(r,c,m))%m - d)%m
    return not (F==0).any()
def set_obs(s,d,a,c,m,p):
    if s%p==0: return d%p!=0
    c0=(-d*pow(s,-1,m))%m
    if c0%p==0: return False   # conservative: non-unit target (never happens for d=6, p>=5); fixed after planted-control failure
    r=np.arange(m,dtype=np.int64); r=r[r%p!=0]
    Sa=np.unique(sgv(r,a,m)); Sa=Sa[Sa%p!=0]; Sc=np.unique(sgv(r,c,m))
    inv=np.array([pow(int(x),-1,m) for x in Sa],dtype=np.int64)
    return not np.isin((c0*inv)%m,Sc).any()
def set_mods(fac):
    out=[]
    for p,e in fac:
        if p<5: continue
        for k in range(1,e+1):
            if p**k<=2_000_000: out.append((p**k,p))
            elif k==1: out.append((None,p))   # only p|s test possible
    return out
def obstructed(A,s,a,c,fac,d=6,gen=GEN):
    for m in gen:
        if gen_obs(A,s,d,a,c,m): return ('G',m)
    for m,p in set_mods(fac):
        if m is None:
            if s%p==0 and d%p: return ('S',p)
        elif set_obs(s,d,a,c,m,p): return ('S',m)
    return None
def job(args):
    b,pairs=args; A,s,D,fac=core(b); p1=s//D
    assert p1>2_000_000
    return b,[(pr,obstructed(A,s,pr[0],pr[1],fac)) for pr in pairs]
if __name__=='__main__':
    J=json.load(open('../kdiv/open_after_J_b1_10.json')); U=json.load(open('../kdiv/open_after_U.json'))
    tasks=[(b,[tuple(x) for x in (J[str(b)] if str(b) in J else U[str(b)])]) for b in range(1,41)]
    out={}
    with Pool(4) as P:
        for b,res in P.imap_unordered(job,tasks):
            m4=[pr for pr,_ in res if pr[0]%2==0 and pr[1]%2==0]
            op=[pr for pr,o in res if o is None]
            out[b]=dict(n=len(res),open=op,obs={str(pr):o for pr,o in res if o})
            print(b,'pairs',len(res),'evenEven(M4)',len(m4),'obstructed',len(res)-len(op),'OPEN',len(op),op,flush=True)
    json.dump(out,open('scan.json','w'))
