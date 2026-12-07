from fractions import Fraction as F
from math import gcd,isqrt,prod
from itertools import product
from pathlib import Path

# Author table is copied byte-for-byte from immutable commit e632fcf.
path=Path(__file__).with_name('terra-p11-source-tab-e632fcf.txt')
lines=path.read_text().splitlines(); count=int(lines[0]); FORB=3*5*7*317
prime=lambda n:n>=2 and all(n%z for z in range(2,isqrt(n)+1))
expected=[n for n in range(943,6200) if prime(n)]
assert count==len(expected)==len(lines)-1 and count<700

def sig(p,e):return sum(p**j for j in range(e+1))
def log_interval(v):
    z=(v-1)/(v+1); z2=z*z; power=z; total=F(0)
    for j in range(4):
        total+=2*power/(2*j+1);power*=z2
    return total,total+2*power/(9*(1-z2))
def check_log(text,value):
    x=F(text); lo,hi=log_interval(value)
    eps=F(1,10**23)
    assert lo-eps < x < hi+eps

checked=0;table={}
for line,p in zip(lines[1:],expected):
    z=line.split();assert int(z[0])==p
    no=int(z[1]);assert len(z)==2+3*no and no<8
    items=[]
    for j in range(no):
        e=int(z[2+3*j]);lo=z[3+3*j];hi=z[4+3*j];height=abs(e)
        assert gcd(sig(p,height),FORB)==1
        check_log(lo,F(sig(p,height),p**height))
        check_log(hi,F(p,p-1) if e<0 else F(sig(p,height),p**height))
        items.append(e);checked+=2
    allow=[e for e in range(1,5) if gcd(sig(p,e),FORB)==1]
    t=5
    while gcd(sig(p,t),FORB)!=1:t+=1
    assert items==allow+[-t]
    table[p]=items
B=104*sig(317,4);C=105*317**4
check_log('0.0064098907260946003266670975822',F(C,B))
print(f'primes={count} table_log_intervals_checked={checked} target_log_checked=True tolerance=1e-23')

L0=prod(F(p,p-1) for p in (947,953,967,971,977));T=F(C,B)
assert L0<T
for c in (157,-1):
    Tm=T if c>0 else T-F(1,B*947**7)
    D=Tm/L0-1;bound=1+F(983,D*982-1)
    assert 5087<bound<5088
    assert F(983,982)*F(5087,5086)>Tm/L0>=F(983,982)*F(5088,5087)
    print(f'c={c} endpoint_numerator={bound.numerator} denominator={bound.denominator} exact_5087_to_5088=True')

six=(947,953,967,971,977,983)
def options(p):
    out=[]
    for e in table[p]:
        z=abs(e); lo=F(sig(p,z),p**z)
        out.append((lo,F(p,p-1) if e<0 else lo))
    return out
sixboxes=allq=survivors=0; eps=F(2,10**9)
for combo in product(*(options(p) for p in six)):
    sixboxes+=1; low=prod(o[0] for o in combo);high=prod(o[1] for o in combo)
    for q in expected:
        if q<=983 or q>5087:continue
        # Whole seventh-block interval enclosure; lo>=1+1/q and hi<=q/(q-1).
        allq+=1
        if low*F(q+1,q)>T+eps or high*F(q,q-1)<T-eps:continue
        for l,u in options(q):
            if low*l<=T+eps and high*u>=T-eps:survivors+=1
assert sixboxes==216 and survivors==0
print(f'p6=983 six_boxes={sixboxes} seventh_prime_trials={allq} interval_survivors={survivors} absolute_band=2e-9')
