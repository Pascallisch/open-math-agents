"""Verify the saved identities by evaluation and independently regenerate the domains."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, gcd, isqrt, prod
import json
from pathlib import Path

A, H0 = 16, 6578560
directory = Path(__file__).resolve().parent


def coeffs_by_differences(f,degree):
    """Return coefficients in the falling factorial basis binom(H,j)."""
    arr=[f(i) for i in range(degree+1)]
    out=[]
    while arr:
        out.append(arr[0])
        arr=[a-b for a,b in zip(arr[1:],arr)]
    return out


def negative_for_large(f,degree):
    c=coeffs_by_differences(f,degree)
    while c and c[-1]==0:
        c.pop()
    k=len(c)-1
    assert k==2 and c[-1]<0
    # For H>=H0 the ratio C(H,j)/C(H,k) decreases in H for j<k.
    assert c[-1]*comb(H0,k)+sum(max(0,c[j])*comb(H0,j) for j in range(k))<0


def saturate(H, offsets):
    p = [H-a for a in offsets]
    return (2*H-6)*prod(p)-2*H*prod(q-1 for q in p)


def saturate_only_one(H,offsets,i):
    p=[H-a for a in offsets]
    tail=[v for j,v in enumerate(p) if j!=i]
    return (2*H-6)*p[i]*prod(v+1 for v in tail)-2*H*(p[i]-1)*prod(tail)


nonabundant=0
for a in combinations_with_replacement(range(2-2*A,A+1,2),3):
    if sum(a)==2:
        negative_for_large(lambda H:saturate(H,a),4)
        nonabundant+=1


MASKS = sorted(set(permutations((1,2,2))))
expected=set()
one_repeat=0
for a in combinations(range(4-2*A,A+1,2),3):
    if sum(a)==4:
        for i in range(3):
            negative_for_large(lambda H:saturate_only_one(H,a,i),4)
            one_repeat+=1
        expected.update((a,mask) for mask in MASKS)
    elif sum(a)>=6:
        expected.add((a,(1,1,1)))


def repunit(p,e):
    return sum(p**j for j in range(e+1))


def E(H,p,exponents):
    return (2*H-6)*prod(repunit(q,e) for q,e in zip(p,exponents)) \
           -2*H*prod(q**e for q,e in zip(p,exponents))


rows=json.loads((directory/'polynomial-certificates.json').read_text())
actual=set()
largest=0
for row in rows:
    a,e=tuple(row['offsets']),tuple(row['exponents'])
    assert (a,e) not in actual
    actual.add((a,e))
    cc=row['certificate']
    assert cc
    seen=set()
    for kind,b,x in cc:
        assert kind in ('r','h') and len(b)==3
        assert all(isinstance(k,int) and 0<=k<=v for k,v in zip(b,e))
        assert (kind,tuple(b)) not in seen
        seen.add((kind,tuple(b)))
        if kind=='h':
            assert x==1 and tuple(b)!=e
        else:
            assert x==1 or 6<=x<=H0-12
        largest=max(largest,x)
    # Both sides have degree at most sum(e)+1. Exact agreement at
    # sum(e)+2 points proves identity without trusting the generator's algebra.
    for H in range(H0,H0+sum(e)+2):
        p=tuple(H-v for v in a)
        target=E(H,p,e)
        total=sum(x*(H if kind=='h' else 1)*prod(q**j for q,j in zip(p,b))
                  for kind,b,x in cc)
        assert target==total>0
assert actual==expected and len(actual)==394 and largest==6578546
print("Bounded shapes:",nonabundant,"fully saturated exclusions,",one_repeat,
      "one-repeat exclusions,",len(actual),"polynomial identities; max coefficient",largest)


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def tail_triples(H):
    triples=set()
    for p in range(H-A,2*H+1,2):
        if (H-3)*p**3<=H*(p-1)**3: break
        if not prime(p) or H%p==0: continue
        for q in range(p+2,4*H+1,2):
            if (H-3)*p*q*q<=H*(p-1)*(q-1)**2: break
            if not prime(q) or H%q==0: continue
            S,T=(H-3)*p*q,H*(p-1)*(q-1)
            assert S<T
            cap=(T-1)//(T-S)
            for r in range(q+2,cap+1,2):
                if prime(r) and H%r: triples.add((p,q,r))
        else: raise AssertionError("second-prime loop must reach a saturated stop")
    else: raise AssertionError("first-prime loop must reach a saturated stop")
    return triples


small_cert = {
 ((307,311,313),(1,1,1)):((307*311,16),(307,93),(1,43)),
 ((307,311,317),(1,1,1)):((307*311,8),(307,149),(1,243)),
 ((307,313,317),(1,1,1)):((307*313,4),(307,122),(1,156)),
 ((311,313,317),(1,2,2)):((311*313*313,20),(311*313,152),(311,281),(1,291)),
 ((311,313,317),(2,1,2)):((311*311*313,28),(311*311,246),(311,58),(1,258)),
 ((311,313,317),(2,2,1)):((311*311*313,44),(311*311,108),(311,280),(1,98)),
}
triples=tail_triples(315)
assert triples=={p for p,e in small_cert} and not tail_triples(1155)
H=315
coins=[d for d in range(1,H) if H%d==0]
sub={0}
for d in coins: sub|={s+d for s in sub}
for p in triples:
    a=tuple(H-v for v in p)
    if sum(a)==4:
        assert all(saturate_only_one(H,a,i)<0 for i in range(3))
        em=MASKS
    else:
        em=[(1,1,1)]
    for e in em:
        terms=small_cert[p,e]
        assert len({w for w,_ in terms})==len(terms)
        assert all(prod(q**j for q,j in zip(p,e))%w==0 and t in sub for w,t in terms)
        assert sum(w*t for w,t in terms)==E(H,p,e)>0
assert Fraction(8,5)*Fraction(37,36)**3<2
print("Small cores: 315 has four saturated triples and six exact certificates; 1155 has none")
