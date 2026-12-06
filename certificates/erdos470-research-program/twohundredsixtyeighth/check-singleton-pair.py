"""Replay actual examples, including the positive exact integer remainder."""
from collections import Counter
from itertools import combinations

MAX = 400_000
sig = [0] * (MAX + 1)
for d in range(1, MAX + 1, 2):
    for n in range(d, MAX + 1, 2*d):
        sig[n] += d

def blocks(n):
    p = 3
    while p*p <= n:
        a, Q = 0, 1
        while n % p == 0:
            n //= p
            a += 1
            Q *= p
        if a:
            yield p, a, Q
        p += 2
    if n > 1:
        yield n, 1, n

counts = Counter()
for N in range(3, MAX+1, 2):
    E = sig[N]-2*N
    if E <= 0:
        continue
    for (p, a, Q), (q, b, R) in combinations(blocks(N), 2):
        if b != 1:
            continue
        H, T = N//q, min(Q,q)
        A = H//Q
        d, L = 2*A-sig[A], 2*H-sig[H]
        if L<=0:
            assert E>=Q
            counts['nondeficient H'] += 1
            continue
        assert d>0 and p*d<4*A
        h = d*p-2*A
        assert h and (p-1)*L == h*Q+sig[A]
        if h<0:
            assert Q<sig[A] and T**3<2*N
            counts['negative gap'] += 1
            continue
        assert q*d*h < 8*A*A and d*h*T**5 < 8*N*N
        if a==1:
            assert T**3<4*N
        elif a>=3:
            assert T**8 < (2*N)**3 and q**3<4*d*N
        else:
            assert L==h*p+h+d and q*L==d*(p**3-1)-h*(p*p+p+1)-E
            C=d*(d+h)**3+h*h*(d+h)**2+E*h**3
            C2=h**4+(3*d+E)*h**3+4*d*d*h*h+3*d**3*h+d**4
            assert C==C2 and C>0 and C%L==0
            assert p<=12*(d*h)**4+E*(d*h)**2
            assert T**41<=(24*8**4)**2*N**16 or T**21<=(2*8**2)**2*E**2*N**8
            if 2*E*h*h>=p:
                assert T**3<=8*d*E*N
            elif h<d:
                assert T<=24**2*d**8
            else:
                assert T**14<=24**3*4**5*d**4*N**5
        counts[f'positive gap a={a}'] += 1
print(f'Exact singleton-larger-base abundant controls through {MAX:,}')
for case,n in sorted(counts.items()):
    print(case,n)
assert counts['positive gap a=2']>0
