"""Toy planted control: random A,s, primes p,r ~ 2^B, exponents (a,c); d := 2A p^a r^c - s σ(p^a) σ(r^c) (generic), F_d = 2A x^a y^c - sσσ - d.
Box centred off the root; Coron must return the planted root.  Negative: d+1 -> no root."""
import random, sys, time
from gmpy2 import next_prime
from coron import coron
from math import gcd
def sig(z,e): return sum(z**i for i in range(e+1))
def poly_shift(A,s,d,a,c,x0,y0):
    import sympy as sp
    x,y=sp.symbols('x y')
    P=sp.Poly(sp.expand(2*A*(x0+x)**a*(y0+y)**c - s*sig(x0+x,a)*sig(y0+y,c) - d),x,y)
    return {m:int(cf) for m,cf in P.terms()}
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
B=int(sys.argv[2]) if len(sys.argv)>2 else 16
for (a,c,kx,ky) in [(2,2,1,1),(3,2,1,1),(2,2,2,2)]:
    A=random.getrandbits(80)|1; s=2*A-random.getrandbits(60)
    p=int(next_prime(random.getrandbits(B))); r=int(next_prime(random.getrandbits(B+8)))
    d=2*A*p**a*r**c - s*sig(p,a)*sig(r,c)
    X=(1<<(B-4))+1; Y=(1<<(B+4))+1
    x0=p-random.randint(-(X//2),X//2); y0=r-random.randint(-(Y//2),Y//2)
    for dd,label in [(d,'planted'),(d+1,'negative')]:
        G=poly_shift(A,s,dd,a,c,x0,y0)
        XX,YY=X,Y
        while gcd(G.get((0,0),0),XX*YY)!=1: XX+=2
        t=time.time(); res=coron(G,a,c,XX,YY,kx,ky,sys.argv[3] if len(sys.argv)>3 else 'pari')
        found = res[0]=='ok' and (p-x0,r-y0) in res[1]
        print((a,c,kx,ky),label,res[0],res[1] if res[0]=='ok' else res[1],'planted found' if found else '', res[2] if res[0]=='ok' else '', '%.2fs'%(time.time()-t))
