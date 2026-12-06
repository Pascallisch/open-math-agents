"""Integer-convolution proof replay and exact support/size lower bounds."""
from fractions import Fraction
import json
from pathlib import Path
from math import isqrt

W=Path(__file__).resolve().parent

def plus(*aa):
    return [sum(a[i] for a in aa if i<len(a)) for i in range(max(map(len,aa)))]

def neg(a):
    return [-u for u in a]

def mul(a,b):
    res=[0]*(len(a)+len(b)-1)
    for j,u in enumerate(a):
        for k,v in enumerate(b):
            res[j+k]+=u*v
    return res

def pmul(aa):
    r=[1]
    for a in aa:
        r=mul(r,a)
    return r

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

profiles=((1,2,2),(2,1,2),(2,2,1))
P=[[[1],[u,1],[u*u,2*u,1]] for u in (-4,-2,2)]
cl={ex:set() for ex in profiles}
seen=set()
tab=json.loads((W/'exterior-divisor-certificates.json').read_text())
for D in tab:
    d,ex=D['divides_C'],tuple(D['tail_exponents'])
    assert ex in profiles and (d,ex) not in seen and 3<=d<10**20
    seen.add((d,ex))
    ds=[j for j in range(1,d+1) if d%j==0]
    atoms=[[d*j] for j in ds]+[[0,d//j] for j in ds]
    atoms+=[plus([-6*d,2*d],neg(plus(*atoms)))]
    terms=[]; selected=set()
    for a,i in D['rows']:
        assert len(a)==3 and all(0<=u<=e for u,e in zip(a,ex))
        assert tuple(a)!=ex and 0<=i<len(atoms) and (tuple(a),i) not in selected
        selected.add((tuple(a),i))
        terms.append(pmul([atoms[i]]+[p[v] for p,v in zip(P,a)]))
    E=plus(pmul([[-6*d,2*d]]+[plus(*p[:e+1]) for p,e in zip(P,ex)]),
          pmul([[0,-2*d]]+[p[e] for p,e in zip(P,ex)]))
    assert not any(plus(*terms,neg(E)))
    if d%3==0 and prime(d//3):
        cl[ex].add(d//3)

assert all({23,29,31,37,41,43}<=cl[ex] for ex in profiles)
print(len(tab),'integer-convolution certificates verified')
for ex in profiles:
    print('profile',ex,'excluded M prime divisors',sorted(cl[ex]))

def lower(avoid):
    f=Fraction(1); prod=1
    primes=(j for j in range(23,10000,2) if j not in avoid and prime(j))
    for k in range(200):
        Mlower=max(97,prod)
        if f>=Fraction(3,2)*(1-Fraction(1,Mlower)):
            c=3*Mlower
            e=len(str((c-4)**6))-1
            assert (c-4)**6>10**e
            return dict(cofactor_rank=k,full_rank=k+4,power_of_ten=e)
        # Raise the saturation bound by the next smallest permitted prime.
        p=next(primes);prod*=p;f*=Fraction(p,p-1)
    raise AssertionError('Not reached')

for ex in (*profiles,'any'):
    avoid=cl[ex] if ex!='any' else set.intersection(*cl.values())
    print(ex,lower(avoid))
