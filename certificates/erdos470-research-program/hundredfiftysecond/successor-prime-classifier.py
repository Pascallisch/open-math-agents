from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path
p0=run_path(str(Path(__file__).with_name('odd-cyclotomic-screen.py')))['allowed']

P=[89,97]
D=[1,2,3,4,6,12]
C={1:[-1,1],2:[1,1],3:[1,1,1],4:[1,0,1],6:[1,-1,1],12:[1,0,-1,0,1]}
S={p:{x*x%p for x in range(1,p)} for p in P}

def evaluate(coeff,x,p):
    z=0
    for v in reversed(coeff):z=(z*x+v)%p
    return z

def ch(v,p):
    return 0 if not v%p else (1 if v%p in S[p] else -1)

def pairlist(w):
    H=p0(w)
    return [(x,y) for x,y in product(range(1,89),range(1,97)) if H>>((x-1)*96+y-1)&1]

C0=pairlist(12)
assert len(C0)==203
vals={(p,d,x):evaluate(C[d],x,p) for p in P for d in D for x in range(1,p)}
derivs={(p,d,x):evaluate([i*v for i,v in enumerate(C[d]) if i],x,p) for p in P for d in D for x in range(1,p)}

def signatures(p,d,x,u):
    xx=pow(x,u,p)
    v=vals[p,d,x]
    vnew=vals[p,d,xx]
    if v:
        return (ch(v*vnew,p),0)
    assert vnew==0 and derivs[p,d,x] and derivs[p,d,xx]
    # u odd; the x^(ℓ−1) derivative factor is a square.
    return (ch(derivs[p,d,x]*derivs[p,d,xx],p),1)

def forbidden_classes(base):
    Ds=[d for d in D if base%d==0]
    pairs=pairlist(base)
    bad=[]
    for u in range(1,1056):
        if gcd(u,1056)!=1:continue
        T={(p,x):[signatures(p,d,x,u) for d in Ds] for p in P for x in range(1,p)}
        W0={l:{x:tuple(s*l**b for s,b in T[89,x]) for x in range(1,89)} for l in [-1,1]}
        W1={l:{x:tuple(s*l**b for s,b in T[97,x]) for x in range(1,97)} for l in [-1,1]}
        for l,k in product([-1,1],repeat=2):
            if not any(W0[l][x]==W1[k][y] for x,y in pairs):
                bad.append((u,l,k))
    return bad
if __name__=='__main__':
    for base in [4,6,12]:
        bad=forbidden_classes(base)
        counts=[sum((l,k)==(l0,k0) for u,l,k in bad) for l0,k0 in product([-1,1],repeat=2)]
        print(base,len(pairlist(base)),len(bad),counts,'sample',bad[:9])
    import json
    with Path(__file__).with_name('successor-prime-classes.json').open('w') as f:json.dump(bad,f,separators=(',',':'));f.write('\n')
