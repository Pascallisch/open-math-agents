"""Exact independent branch controls: no floating-point comparisons."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

MAX = 200_000
sig = [0] * (MAX+1)
for d in range(1, MAX+1, 2):
    for n in range(d, MAX+1, 2*d):
        sig[n] += d


def full_blocks(n):
    for p in range(3, n+1, 2):
        if p*p > n:
            break
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if a:
            yield p, a, p**a
    if n > 1:
        yield n, 1, n


counts = Counter()
for n in range(3, MAX+1, 2):
    excess = sig[n] - 2*n
    if excess <= 0:
        continue
    for (p, a, Q), (q, b, R) in combinations(full_blocks(n), 2):
        A = n//(Q*R)
        H, T = A*Q, min(Q, R)
        S = sig[A]
        d = 2*A-S
        if not d or sig[H] == 2*H:
            counts['perfect divisor'] += 1
            continue
        if d < 0:
            assert excess >= Q*R
            counts['abundant A'] += 1
            continue
        J = F(S*p*q, A*(p-1)*(q-1))
        assert 2 < J < F(15, 4) and p*d < 4*A
        if a == 1:
            assert T**3 < 4*n
        h = d*p-2*A
        delta = 2*H-sig[H]
        assert h and (p-1)*delta == h*Q+S
        if b >= 2:
            assert J*(1-F(1,p*Q))*(1-F(1,q*R)) == F(sig[n],n)
            assert 1 <= F(excess*(p-1)*(q-1), Q*R) + J*A*(F(q-1,Q)+F(p-1,R))
            assert T**(2*b-2) <= (2*excess)**b or T**(3*b-1) <= (15*n)**b
            counts['both saturation', b] += 1
        elif delta < 0:
            assert excess >= R + sig[H]
            counts['singleton abundant H'] += 1
        else:
            assert delta > 0 and R*delta == sig[H]-excess
            if h < 0:
                assert Q<S and T**3 < 2*n
            else:
                assert R*d*h < 8*A*A and T**5 < 8*n*n
            counts['singleton deficient H', 'h<0' if h<0 else 'h>0'] += 1
        assert T <= 2*excess or T**5 <= (15*n)**2
print(f'All exact pair controls pass through {MAX:,}')
for key, total in sorted(counts.items(), key=lambda row: str(row[0])):
    print(key, total)
assert sum(v for k,v in counts.items() if isinstance(k,tuple) and k[0]=='both saturation' and k[1]>=3)>0
