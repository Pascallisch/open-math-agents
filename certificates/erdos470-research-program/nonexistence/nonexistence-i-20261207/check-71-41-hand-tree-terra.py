"""Exact primes and divisor-sum edges used in the symbolic 71/41 tree."""
from math import isqrt
from fractions import Fraction

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def sig(p,e):return sum(p**j for j in range(e+1))

edges={
 (3,4):[11], (5,2):[31], (5,4):[11,71],
 (11,2):[19], (19,4):[151],
 (31,4):[5,11,17351],
 (41,2):[1723], (41,4):[5,579281],
 (579281,2):[331,541,1051], (579281,4):[5,2131,1123759171],
 (1723,2):[3,990151], (1723,4):[6101,1445413861],
 (990151,2):[3,2212009,147739],
 (2212009,2):[3,232999334671], (2212009,4):[31,373951],
 (147739,2):[3,9721,106921], (147739,4):[61,22651],
 (1445413861,2):[3,43853794861], (1445413861,4):[5,72161,457091],
 (43853794861,2):[3,12204001,1864921],
 (12204001,2):[3,331], (6101,2):[31],
 (457091,2):[9456961], (72161,2):[866869],
 (866869,4):[31,5020441],
}
primes={p for p,_ in edges}|{q for out in edges.values() for q in out}|{3,5,41,71}
assert all(prime(p) for p in primes)
assert all(sig(p,e)%q==0 for (p,e), qs in edges.items() for q in qs)
assert Fraction(sig(3,2)*sig(5,2),3**2*5**2)==Fraction(403,225)>Fraction(71,41)
for q in [331,541,1051,2131,1123759171,151,31,1445413861,9456961,5020441,232999334671,373951,9721,61,22651,990151,43853794861,12204001,1864921]:
    assert q%15==1
for q in [579281,6101,457091,72161]:assert q%15==11
for q in [2212009,147739,866869]:assert q%15==4
print('PASS',len(edges),'verified edges',len(primes),'prime bases')
