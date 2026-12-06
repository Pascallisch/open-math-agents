"""Exact controls: true integers, finite direct replay, and deep synthetic cases."""
from itertools import product
from math import factorial, gcd, isqrt, prod
from pathlib import Path
import random
from runpy import run_path


solve = run_path(str(Path(__file__).with_name('enumerate-exponents.py')))['solve']


def gs(q, e):
    return sum(pow(q,j) for j in range(e+1))


def direct(C,s,ps,es):
    return 2*C*prod(q**e for q,e in zip(ps,es))-s*prod(gs(q,e) for q,e in zip(ps,es))


def check(C,s,ps,d,cap,masks=None):
    actual, stat = solve(C,s,ps,d,masks)
    assert stat['terminal_calls'] <= factorial(len(ps))
    assert all(direct(C,s,ps,es)==d for es in actual)
    def permitted(es):
        return masks is None or all(m in (0,min(e,3)) for m,e in zip(masks,es))
    target = [es for es in product(range(1,cap+1), repeat=len(ps))
              if permitted(es) and direct(C,s,ps,es)==d]
    assert [es for es in actual if max(es)<=cap] == target
    return actual


def true_sigma(n):
    return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)


for ps,d in [((409,6299),210),((431,3529),-150)]:
    assert all(q>1 and all(q%i for i in range(2,isqrt(q)+1)) for q in ps)
    N = 1155*prod(ps)
    s = true_sigma(1155)
    assert 2*N-true_sigma(N)==d
    assert check(1155,s,ps,d,5)==[(1,1)]
    assert check(1155,s,ps,d,5,(1,2))==[]
    print('true integer',N,'signed deficiency',d,'vectors',(1,1))


def synthetic(ps,es,d):
    # Choose C and s such that s*sigma(U) = 2CU-d.
    # This is a numerical control, not a claim that s equals sigma(C).
    U=prod(p**e for p,e in zip(ps,es))
    S=prod(gs(p,e) for p,e in zip(ps,es))
    g=gcd(2*U,S)
    if d%g:
        return None
    step=S//g
    root=(d//g)*pow(2*U//g,-1,step)%step
    for j in range(2,100):
        C=root+j*step
        if C%2 and gcd(C,U)==1 and C>=2*abs(d):
            s=(2*C*U-d)//S
            assert direct(C,s,ps,es)==d
            if C<=s<2*C:
                return C,s
    return None


rng=random.Random(470215)
pool=(3,5,7,11,13,17,19,23,29,31,37,41,43)
count=0
for i in range(180):
    R = 2+i%4
    d = (0,2,-2)[i%3]
    ps = sorted(rng.sample([q for q in pool if q>R and (d<=0 or q>=2*R+1)],R))
    es = tuple(rng.choice((2,4,6,8)) for _ in ps)
    core=synthetic(ps,es,d)
    if core is None:
        continue
    masks=tuple(rng.choice((0,min(e,3))) for e in es)
    assert es in check(*core,ps,d,5,masks)
    assert es in check(*core,ps,d,5)
    count+=1
assert count>=80
print('synthetic finite direct-box comparisons',2*count)

deep=0
for es in ((144,336,552,1368),(420,840,1260,2100),(1680,1848,2184,3024)):
    ps=(11,13,17,19)
    for d in (-2,0,2):
        core=synthetic(ps,es,d)
        if core is None:
            continue
        found, stat=solve(*core,ps,d)
        assert es in found and all(direct(*core,ps,f)==d for f in found)
        assert stat['terminal_calls']<=factorial(len(ps))
        deep+=1
assert deep>=3
print('deep synthetic comparisons',deep,'largest seeded exponent',3024)
