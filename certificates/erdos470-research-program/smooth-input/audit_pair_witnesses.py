from hashlib import sha256
from math import prod
from pathlib import Path
import gzip
import sys

from sympy import factorint

p = Path(sys.argv[1])
seen = set()
with gzip.open(p, 'rt') as stream:
    for row in stream:
        n, *omitted = map(int, row.split())
        assert n not in seen and n % 2 and len(omitted) == len(set(omitted))
        assert all(0 < d < n and n % d == 0 for d in omitted)
        factors = factorint(n)
        assert sum(q > 31 for q in factors) == 2
        sigma = prod((q ** (e + 1) - 1) // (q - 1) for q, e in factors.items())
        assert sum(omitted) == sigma - 2 * n > 0
        seen.add(n)
print(len(seen), 'positive ordinary witnesses', sha256(p.read_bytes()).hexdigest())
