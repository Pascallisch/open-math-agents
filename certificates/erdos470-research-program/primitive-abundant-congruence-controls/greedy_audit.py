"""Independent replay with an exact hyperbola endpoint and divisor test."""
from pathlib import Path
from math import isqrt
import json

folder = Path(__file__).resolve().parent
rows = [json.loads(s) for s in (folder/'greedy-witness.jsonl').read_text().splitlines()]
limit = 100000
sieve = bytearray([1])*(limit+1)
sieve[:2] = bytes(2)
for d in range(2,isqrt(limit)+1):
    if sieve[d]:
        sieve[d*d::d] = bytes(len(range(d*d,limit+1,d)))
primes = [x for x,b in enumerate(sieve) if b]
assert [x['start'] for x in rows] == [p for p in primes if 7<=p<75]
unique_prefixes = set()
prime_pairs = integer_pairs = 0
for row in rows:
    start=row['start']
    n,s = 9,13
    count=0
    prev=start-1
    for z in (v for v in primes if v>=start and v%3==1):
        if s>=2*n:
            break
        d=2*n-s
        const=s*s+d*(s-6)
        upper=(s+isqrt(const))//d
        assert upper < limit
        count+=1
        for p in range(max(prev+1,s//d+1),upper+1):
            if not sieve[p]:
                continue
            prime_pairs+=1
            h=d*p-s
            if const % h:
                continue
            k=const//h
            if (k+s)%d:
                continue
            q=(k+s)//d
            if q>p:
                assert d*p*q == s*(p+q+1)-6
                integer_pairs+=1
                assert q<=limit and not sieve[q], (start,prev,p,q)
        unique_prefixes.add((n,prev))
        n*=z
        s*=z+1
        prev=z
    assert s>=2*n and count==row['prefixes'] and not row['hits']
print('starts',len(rows),'prefix visits',sum(r['prefixes'] for r in rows),
      'distinct (core, lower cutoff)',len(unique_prefixes),
      'penultimate primes, sharper replay',prime_pairs,'ordered integer finals',integer_pairs)
print('primary penultimate primes including looser endpoint',sum(r['tested'] for r in rows),
      'maximum primary endpoint',max(r['maximum'] for r in rows))
