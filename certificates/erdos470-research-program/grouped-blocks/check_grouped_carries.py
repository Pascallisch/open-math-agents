"""Replay fractional identities and reconstruct all actual proper divisors used."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod, isqrt


def digits(n):
    choices = {0: ()}
    for d in range(1, n + 1):
        if n % d == 0:
            choices.update({v + d: parts + (d,) for v, parts in choices.items()
                            if v + d not in choices})
    return choices


def equal_blocks(bs):
    k = len(bs)
    r = bs[0] % k
    assert all(b % k == r for b in bs)
    first, last = bs[:k-r], bs[k-r:]
    coeffs = {(p,): p//k for p in first}
    coeffs.update({(q,): q//k+1 for q in last})
    coeffs.update({(p, q): (q-p)//k for p in first for q in last})
    return coeffs


def mixed_star(bs):
    k = len(bs)
    p = min(bs, key=lambda b: Fraction(b % k, b))
    coeffs = {(q,): q//k for q in bs}
    coeffs[(p,)] += p % k
    coeffs.update({(p,q): ((q % k)*p - (p % k)*q)//k for q in bs if q != p})
    return coeffs


def flexible(bs, allowed):
    """A small reference DP on the n_q, with all allowed noncanonical digits."""
    for p in bs:
        states = {0: {}}
        for q in bs:
            if q == p:
                continue
            arms = {}
            for x in allowed:
                for y in range((-p*x) % q, max(allowed)+1, q):
                    if y in allowed and (p*x+y)//q <= p:
                        arms[(p*x+y)//q] = {(q,):x, (p,q):y}
            states = {s+n: other | arm for s,other in states.items()
                      for n,arm in arms.items() if s+n <= p}
        for s, parts in states.items():
            if p-s in allowed:
                return parts | {(p,): p-s}
    return None


def check_unit(coeffs):
    assert all(isinstance(v,int) and v>=0 for v in coeffs.values())
    assert sum(Fraction(v,prod(ds)) for ds,v in coeffs.items()) == 1


def isprime(n):
    return n >= 2 and all(n % x for x in range(2, isqrt(n)+1))


def certify(h, bs, coeffs, choices):
    check_unit(coeffs)
    rad = (3,5,7,11) + bs
    assert len(set(rad)) == len(rad) and all(map(isprime,rad))
    assert prod(rad[:4]) == h
    sig = prod(p+1 for p in rad)
    Q = prod(bs)
    N = h*Q
    deficiency = 2*h - max(choices)
    divisors = [d*Q for d in range(1,h) if h%d==0]
    for ds,m in coeffs.items():
        divisors.extend(d*(Q//prod(ds)) for d in choices[m*deficiency])
    assert len(divisors)==len(set(divisors)) and sum(divisors)==N
    assert all(0<d<N and N%d==0 for d in divisors)
    assert all(sig//(p+1) < 2*(N//p) for p in rad)
    assert sig>2*N
    print(bs, 'N',N,'excess',sig-2*N,'max digit', max(coeffs.values()),
          'proper divisors used',len(divisors))


choices = digits(1155)
allowed = {u//6 for u in choices if u%6==0}
assert allowed == set(range(385)) - {192}
count = 0
for k in range(2,7):
    for bs in combinations((13,17,19,23,29,31,37,41,43,47,53), k):
        check_unit(mixed_star(bs))
        if len({b%k for b in bs})==1:
            check_unit(equal_blocks(bs))
        count+=1
print('mixed identity tuples',count)
controls = [(757,761),(1117,1123,1129),(1109,1117,1123)]
for bs in controls:
    coeffs = equal_blocks(bs) if len({b%len(bs) for b in bs})==1 else mixed_star(bs)
    certify(1155, bs, coeffs, choices)
# A genuinely mixed group where the flexible pivot succeeds although the
# equal-residue rule does not apply and the fixed mixed star overflows.
bs=(1423,1427,1429,1439)
assert len({b%len(bs) for b in bs})>1
assert not set(mixed_star(bs).values()) <= allowed
coeffs=flexible(bs,allowed)
assert coeffs is not None
certify(1155,bs,coeffs,choices)
# A noncanonical arm can work where its normalized x falls in a hole.
p,q,x,y=5,7,1,9
assert (p*x+y)//q==2 and (p*x+y)%q==0
assert divmod(2*q,p)==(2,4)
assert x in {0,1,9} and y in {0,1,9} and 2 not in {0,1,9}
