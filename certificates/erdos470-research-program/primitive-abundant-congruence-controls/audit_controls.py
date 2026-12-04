"""Independent integer checks using the published endpoints and a sieve."""
import hashlib
import json
from math import gcd, isqrt, prod
from pathlib import Path

here = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (here / 'near-controls.jsonl').read_text().splitlines()]
limit = max(max(row['last_pair'] + [row['bulk_next']]) for row in rows)
sieve = bytearray([1]) * (limit + 1)
sieve[:2] = bytes(2)
for p in range(2, isqrt(limit) + 1):
    if sieve[p]:
        span = range(p*p, limit+1, p)
        sieve[p*p::p] = bytes(len(span))

for row in rows:
    mod, end = row['modulus'], row['bulk_next']
    primes = [q for q in range(row['floor']+1, end)
              if sieve[q] and q % 3 == 1 and gcd(q, mod) == 1]
    assert sieve[end] and end % 3 == 1 and gcd(end,mod) == 1
    primes = sorted(primes + row['last_pair'])
    assert all(sieve[q] and gcd(q,9) == 1 for q in primes)
    assert len(set(primes)) == len(primes) == row['fresh_count']
    assert hashlib.sha256(' '.join(map(str,primes)).encode()).hexdigest() == row['prime_list_sha256']
    sigma = 13 * prod(q+1 for q in primes)
    n = 9 * prod(primes)
    excess = sigma - 2*n
    assert excess > 6 and (excess-6) % mod == 0
    assert sigma*4 < (2*(n//3))*13
    for q in primes:
        assert sigma//(q+1) < 2*(n//q)
    # Induct on the ordered prime layers. At the last layer only proper
    # divisors of the predecessor need pass. The maximal index among them
    # is attained by one of the one-prime deletions.
    absolute, divisor_sum = 9, 13
    folded = True
    for i,q in enumerate(primes):
        if i == len(primes)-1:
            predecessors = [(absolute//3, divisor_sum//13*4)]
            predecessors += [(absolute//p,divisor_sum//(p+1)) for p in primes[:i]]
        else:
            predecessors = [(absolute,divisor_sum)]
        folded &= all(q*(2*d-s) >= 2*d for d,s in predecessors)
        absolute *= q
        divisor_sum *= q+1
    assert (absolute,divisor_sum) == (n,sigma)
    assert folded
    print(f'm={mod}: {len(primes)} primes, primitive, true excess >6, '
          'all proper divisors pass the gap induction')
