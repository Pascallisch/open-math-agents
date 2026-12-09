"""One b=1 box: small prime q in [lo,hi] (all integers), exponent eq; big prime exponent eb, big in [blo,bhi] where
   blo = floor(rho(hi)) + 1 - 1 (r = floor(rho)+1 > rho, rho decreasing in q;  rho = s*sigma(q^eq)/E_eq(q) exact),
   bhi = floor(lo*s/L(lo)) + 1   (Lemma S: r-1 < qs/L, decreasing).   Then Coron certificate on G(x,y)=F(q0+x, y0+y)."""
import sys, time, json; sys.path.insert(0,'../../p27'); sys.path.insert(0,'..')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S,E
from coron import coron
from math import gcd
import sympy as sp
A,s,D=[int(v) for v in A_of(1)]
p1=int(next_prime(s//D)); qmax=2*s//D+2; th=2*A
def box(eq,eb,lo,hi,kx,ky,backend='pari',dump=None):
    L=lambda q: D*q-2*A
    rho_hi_floor = (s*int(S(hi,eq)))//int(E(D,s,hi,eq))
    blo=rho_hi_floor; bhi=(lo*s)//L(lo)+1
    blo=max(blo,lo)
    q0=(lo+hi)//2; y0=(blo+bhi)//2
    X=max(q0-lo,hi-q0,1); Y=max(y0-blo,bhi-y0,1)
    x,y=sp.symbols('x y')
    sig=lambda z,e: sum(z**i for i in range(e+1))
    P=sp.Poly(sp.expand(2*A*(q0+x)**eq*(y0+y)**eb - s*sig(q0+x,eq)*sig(y0+y,eb) - 6),x,y)
    G={m:int(c) for m,c in P.terms()}
    X=int(next_prime(X)); Y=int(next_prime(Y))
    while G.get((0,0),1)%X==0: X=int(next_prime(X))
    while G.get((0,0),1)%Y==0: Y=int(next_prime(Y))
    t=time.time(); res=coron(G,eq,eb,X,Y,kx,ky,backend,dump)
    return dict(exps=[eq,eb],q=[lo,hi],big=[blo,bhi],X=X.bit_length(),Y=Y.bit_length(),kx=kx,ky=ky,status=res[0],
                roots=res[1] if res[0]=='ok' else None, reason=None if res[0]=='ok' else res[1],
                info=res[2] if res[0]=='ok' else None, sec=round(time.time()-t,2))
if __name__=='__main__':
    eq,eb,kexp,kx,ky=map(int,sys.argv[1:6]); be=sys.argv[6] if len(sys.argv)>6 else 'pari'
    lo=max(p1,(th+(1<<kexp)*D+D-1)//D); hi=min(qmax,(th+(1<<(kexp+1))*D)//D)
    dump=sys.argv[7] if len(sys.argv)>7 else None
    out=box(eq,eb,lo,hi,kx,ky,be,dump)
    if dump: import json as _j; d=_j.load(open(dump)); d.update(box_meta=dict(b=1,exps=[eq,eb],K=kexp,q=[int(lo),int(hi)],big=out['big'])); _j.dump(d,open(dump,'w'))
    print(json.dumps(out))
