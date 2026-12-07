"""Director's independent checks of Existence's factored controls and positive witnesses."""
from math import gcd, isqrt, prod
from pathlib import Path
import json

source = Path(__file__).resolve().parents[3] / 'existence/e942-20261207'
data = json.loads((source/'residual-prime-parameters.json').read_text())


def prove_prime(n, v, a):
    if not v:
        assert 2 <= n < 10**8 and all(n % d for d in range(2, isqrt(n)+1))
        return
    f = 17**v
    assert (n-1) % f == 0 and pow(a, n-1, n) == 1
    assert gcd(pow(a, (n-1)//17, n)-1, n) == 1
    # Every possible prime factor is 1 modulo f by the multiplicative order.
    if f*f >= n:
        return
    assert n < f**3//8
    # If composite, n=(1+if)(1+jf). The inequality forces i+j <= ij+1 < f.
    coeff = (n-1)//f
    mul, add = divmod(coeff, f)
    disc = add*add-4*mul
    assert disc < 0 or isqrt(disc)**2 != disc


for row in data['initial_prime_powers']:
    prove_prime(row[0], 0, 0)
for cert in data['square_prime_certificates']:
    prove_prime(*cert)
for pair in data['pairs']:
    digits = pair['digits_Q']
    base = list(map(tuple, data['initial_prime_powers']))
    base += [(n,2) for n, _, _ in data['square_prime_certificates'][:pair['squares']]]
    for positive in (True, False):
        cert = pair['positive_F_terminal' if positive else 'negative_F_terminal']
        prove_prime(*cert)
        entries = sorted([*base, (cert[0],1)])
        assert len(entries) == len({p for p, h in entries})
        Q = prod(p**h for p, h in entries)
        sig = prod(sum(p**j for j in range(h+1)) for p,h in entries)
        F = 104*sig-105*Q-157
        N = 315*Q
        E = 624*sig-2*N
        assert gcd(315,Q)==1 and E == 6*(F+157) and len(str(Q))==digits
        assert (F>0 and E>0) if positive else (F<0 and E<0)
        assert abs(F)*10**{752:170,1051:253}[digits] < Q
        if positive:
            all_entries = sorted([(3,2),(5,1),(7,1),*entries])
            exponents = (source/f'residual-prime-witness-{digits}.txt').read_text().splitlines()
            ds = set()
            for code in exponents:
                assert len(code) == len(all_entries) and code.isascii() and code.isdecimal()
                d = prod(p**int(e) for (p, _), e in zip(all_entries, code))
                assert 1 <= d < N and N % d == 0 and d not in ds
                ds.add(d)
            assert len(ds)=={752:1050,1051:1402}[digits] and sum(ds)==E
            for p,h in all_entries:
                sp=sum(p**i for i in range(h+1))
                deleted=(624*sig//sp)*(sp-p**h)
                assert deleted < 2*(N//p)
            print(digits,'digit positive cofactor, all prime deletions deficient, actual excess represented by',len(ds),'distinct divisors')
        else:
            print(digits,'digit negative cofactor, true deficiency confirmed')
