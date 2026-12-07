"""Literal lower-digit controls for an absorbed prime supplying a much larger prime."""
from fractions import Fraction as F
from math import isqrt


def subset_table(coins):
    prefixes = [1]
    for coin in coins:
        prefixes.append(prefixes[-1] | (prefixes[-1] << coin))
    return prefixes


def reconstruct(coins, prefixes, target):
    result = []
    for i in range(len(coins)-1, -1, -1):
        if (prefixes[i] >> target) & 1:
            continue
        target -= coins[i]
        assert target >= 0 and (prefixes[i] >> target) & 1
        result.append(coins[i])
    assert target == 0
    return result


P0 = 9*5**6
coins = sorted(3**i*5**j for i in range(3) for j in range(7))
table = subset_table(coins)
l, u = (29*P0+89)//90, (22*P0)//45-1
W = u-l
assert (table[-1]>>l) % (1 << (W+1)) == (1 << (W+1))-1
r, h = 17, 6
P = P0*r**2
A = r**(h-2)
q = sum(r**k for k in range(h+1))
assert q == 25_646_167 and all(q%d for d in range(2, isqrt(q)+1))
assert q > A and F(q,P) > F(4,25)
i, V = 0, 1
while W*V < q-1:
    V = r*V+1
    i += 1
assert 0 < i <= h and F(u*V,P*q) < F(1,100)
D = P*q*q
carrier = A*D
assert isqrt(carrier)**2 == carrier
for residue in (0,1,9,q//7,q//3,q//2,q-2,q-1):
    n = l*V+(residue-l*V)%q
    assert l*V <= n <= u*V and n%q == residue
    remaining = n-l*V
    used = []
    for j in range(i,-1,-1):
        step = r**j
        digit = min(W,remaining//step)
        remaining -= digit*step
        used.extend(step*d for d in reconstruct(coins,table,l+digit))
    assert remaining == 0 and sum(used) == n and len(set(used)) == len(used)
    assert all(d%q and A*P%d == 0 and carrier%((D//(P*q))*d) == 0 for d in used)
print("donor prime, whole output, preceding and current denominator",r,q,P0,P)
print("lowest interval height",i,"upper cost / (Pq)",F(u*V,P*q),"eight literal lifts")

# Check the exceptional square donor congruences and the exact small prime-denominator control.
for r in (11,17,47,101):
    for h in (2,4,6,12):
        S = 2*r**h-1
        assert S%3 == 1 and S%5 in (1,2)
num = 1
den = 1
for r in (3,13,61):
    num *= r*r+r+1
    den *= r*r
assert F(num,den) == F(97,61)
print("square-donor head valuations and genuine 97/61 control checked")
