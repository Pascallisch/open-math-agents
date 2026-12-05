"""Exact finite residue, polynomial and actual-core verification for the beyond-s reduction."""
from pathlib import Path
from itertools import islice, count, combinations
from math import gcd,isqrt,prod
from fractions import Fraction as Q
import json
import sympy as s
pdir=Path(__file__).resolve().parent
details={}
for u in range(1,30,2):
    details[u]=[d for d in range(0,30,2) if gcd(u+d,30)==1]
assert all(len(x)==8 for x in details.values()) and min(map(sum,details.values()))==92
for m in range(4,17):
    vals=[]
    for r in range(1,30,2):
        t=list(islice((z for z in count(-2*m+2,2) if gcd(r+z,30)==1 and (z or m>=6)),m))
        vals.append((sum(t)+m*(m-1)//2,max(1-t[0],t[-1])))
    L=min(a for a,b in vals);B=max(b for a,b in vals)
    assert L>Q(m*B*B,32*m*m-B)
    print('small tail residue comparison',m,L,B)
def sign_at(f,sign):
    z=s.symbols('z')
    p=s.Poly(s.expand(f.subs(x,z+288)),z)
    assert all(sign*c>0 for c in p.all_coeffs())
    return str(p.as_expr())
x=s.symbols('x');ps=[x-4,x-2,x+2]
for a,b in combinations(range(3),2):
    c=next(j for j in range(3) if j not in (a,b))
    F=(x-3)*(ps[a]+1)*(ps[b]+1)*ps[c]-x*ps[a]*ps[b]*(ps[c]-1)
    print('two singleton sign after shift',a,b,sign_at(F,-1))
def E(ex):
    return s.expand(2*((x-3)*prod(sum(p**j for j in range(e+1)) for p,e in zip(ps,ex))-x*prod(p**e for p,e in zip(ps,ex))))
patterns=[(1,2,2),(2,1,2),(2,2,1)]
for ex in patterns:print('one singleton abundance',ex,sign_at(E(ex),1))
ds=(9,15,21,33,39,51,57)
tab=json.loads((pdir/'three-tail-symbolic-certificates.json').read_text())
seen=set()
for c in tab:
    d=c['divides_C'];ex=tuple(c['tail_exponents'])
    assert (d,ex) not in seen;seen.add((d,ex))
    dd=s.divisors(d);atoms=list(map(s.S,dd))+[x/u for u in dd]
    atoms += [2*x-6-sum(atoms)]
    rows=[(tuple(a),i) for a,i in c['rows']]
    assert len(set(rows))==len(rows)
    ans=0
    for a,i in rows:
        assert len(a)==3 and all(0<=av<=avmax for av,avmax in zip(a,ex))
        assert a!=ex and 0<=i<len(atoms)
        ans+=atoms[i]*prod(p**v for p,v in zip(ps,a))
    assert s.expand(ans-E(ex))==0
assert seen=={(d,e) for d in ds for e in patterns}
print('21 exact polynomial omission certificates verified')
def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def sigma(n):return sum({v for j in range(1,isqrt(n)+1) if n%j==0 for v in (j,n//j)})
small=[n for n in range(289,57**2+1,2) if 2*n-sigma(n)==6
       and all(prime(n+j) for j in (-4,-2,2))
       and any(n%d==0 and n<=d*d for d in ds)]
assert small==[315]
print('only possible atom-collision case with required primes:',small)
