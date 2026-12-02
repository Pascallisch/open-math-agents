"""Enumerate small moduli and find prime-pair examples in the three wider families."""
from itertools import product
from math import gcd,lcm,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import M,S,ALL_HOLES,X0,X1,Y1,prime

def cases(r,m):
    units=[v for v in range(m) if v%r]
    tail={(1,1)}
    for _ in range(3):
        tail={((a*(z+1))%m,(b*z)%m) for a,b in tail for z in units}
    n=0
    for c,b in product(range(m),repeat=2):
        if r in (2,3) and (c%r or not b%r):continue
        g=gcd(m,gcd(c,b))
        predicted={e for e in range(0,m,g) if g==m or c//g%r!=0 or e//g%r!=0}
        observed={(c*a-b*d)%m for a,d in tail}
        assert observed==predicted,(r,m,c,b)
        n+=1
    return n

def examples():
    primes=[p for p in range(X0,X0+2000) if prime(p)]
    assert len(primes)>30
    for k in (-5,-3,-1):
        for x,y in product(primes,repeat=2):
            if y<=x:continue
            e=M+x+y+k
            if e>=3*x or e%36 not in (6,30):continue
            if any(0<=e-h<=S and e-h not in ALL_HOLES for h in (0,x,y,x+y)):continue
            C=S*(x+1)*(y+1);B=2*M*x*y;g=gcd(C,B)
            if e%g or gcd(e//g,C//g)!=1:continue
            print('wide local example',k,x,y,e,'gcd',g);break
        else:raise AssertionError(k)

if __name__=='__main__':
    for r,m in [(2,16),(3,27),(5,5),(7,7),(11,11),(13,13),(5,25),(7,49)]:
        print('coefficient pairs at modulus',m,cases(r,m))
    examples()
