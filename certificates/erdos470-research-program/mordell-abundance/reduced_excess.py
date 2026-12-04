"""For the two published point tables and E <= LIMIT, invert every reduced ratio.

python reduced_excess.py positive /tmp/e470-scout-mordell 1000
"""
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
import json
import runpy
import subprocess
import sys

base = runpy.run_path(str(Path(__file__).with_name('mordell_scale.py')))
records, factors = base['records'], base['factors']


@lru_cache(30000)
def factored_numerator(z, power, remove):
    f = {}
    for p, e in factors(z):
        v = power * e
        while remove % p == 0:
            remove //= p
            v -= 1
        if v:
            f[p] = v
    assert remove == 1
    return f


def run(sign, prefix, cap):
    seen = {}
    hits = {}
    tested = 0
    for i in range(1, 11):
        suff = 'p' if sign == 'positive' else 'n'
        path = Path(f'{prefix}-{suff}{i}.pdf')
        table = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode()
        for k, points in records(table):
            for x, y in points:
                if min(x, y) <= 0:
                    continue
                assert y*y == x**3 + k
                z, power = (x, 3) if k > 0 else (y, 2)
                value = z**power
                common = gcd(value, abs(k))
                delta = abs(k)//common
                if delta > cap:
                    continue
                a = value//common
                key = a, delta
                if key in seen:
                    continue
                seen[key] = abs(k)
                if a % 4 == 0:
                    continue
                first, step = (2,4) if a % 2 else (1,2)
                for d in range(first, cap//delta + 1, step):
                    n, e = a*d//2, delta*d
                    assert n % 2 and 0 < e <= cap
                    f = factored_numerator(z, power, common).copy()
                    for p, v in factors(d):
                        f[p] = f.get(p, 0)+v
                    f[2] -= 1
                    assert prod(p**v for p,v in f.items()) == n
                    sigma = prod((p**(v+1)-1)//(p-1) for p,v in f.items())
                    tested += 1
                    if sigma == 2*n+e:
                        hits[n] = (e, a, delta, abs(k))
        print(i, len(seen), tested, len(hits), flush=True)
    print(json.dumps(sorted((n,*row) for n,row in hits.items())))


if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], int(sys.argv[3]))
