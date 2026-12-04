"""Replay Bennett--Ghadermarzi's complete positive Mordell tables for odd abundance.

Usage: python mordell-output.py /tmp/e470-scout-mordell
The files at PREFIX-p1.pdf through PREFIX-p10.pdf are reused if present.
Dependencies: Python 3, sympy, pdftotext.
"""
import argparse
from functools import cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import re
import subprocess
from urllib.parse import quote
from urllib.request import urlopen

from sympy import factorint, isprime


ROOT = "https://personal.math.ubc.ca/~bennett/"
HEADERS = re.compile(r'(?m)^\s*(\d+)\s+(\d+)\s+(?=\[)')
POINTS = re.compile(r'\[\s*(-?\d+)\s*,\s*(-?\d+)\s*\]')


@cache
def factor(n):
    result = {int(p): int(e) for p, e in factorint(n).items()}
    assert prod(p**e for p, e in result.items()) == n
    assert all(p < 2**64 and isprime(p) for p in result)
    return result


@cache
def choices(h):
    """For sG|X and s³G²|2k, both s and G divide h=gcd(X,2k)."""
    choices = [(1, 1)]
    for p, e in factor(h).items():
        next_choices = []
        for s, G in choices:
            for v in (0, 1):
                for w in range(1 if p == 2 else 1 + min(2, e)):
                    if v + w <= e:
                        next_choices.append((s*p**v, G*p**w))
        choices = next_choices
    return choices


@cache
def excess(u, G):
    factors = {p: 3*e for p, e in factor(u).items()}
    for p, e in factor(G).items():
        factors[p] = factors.get(p, 0) + e
    sigma = prod((p**(e+1)-1)//(p-1) for p,e in factors.items())
    return sigma - 2*G*u**3


def pdf_name(i):
    lo = ('0', '10^6')[i-1] if i <= 2 else str(i-1) + '*10^6'
    hi = ('10^6' if i == 1 else '10^7' if i == 10 else str(i) + '*10^6')
    return lo + '-' + hi + 'n.pdf'


def read_part(prefix, i):
    local_pdf = Path(f'{prefix}-p{i}.pdf')
    if not local_pdf.exists():
        with urlopen(ROOT + quote(pdf_name(i), safe='-'), timeout=60) as response:
            local_pdf.write_bytes(response.read())
    digest = sha256(local_pdf.read_bytes()).hexdigest()
    data = subprocess.check_output(['pdftotext', '-layout', str(local_pdf), '-']).decode()
    parts = HEADERS.split(data.replace('\f', '\n'))
    assert not parts[0].strip() and len(parts) % 3 == 1
    return digest, zip(parts[1::3], parts[2::3], parts[3::3])


def main(prefix):
    found = []
    rows = points = high_points = candidates = positive = high = high_positive = 0
    max_high = last = 0
    for i in range(1, 11):
        digest, records = read_part(prefix, i)
        for k_text, n_text, point_text in records:
            k, n = int(k_text), int(n_text)
            assert last < k and (i-1)*10**6 < k <= i*10**6
            last = k
            pairs = [(int(x), int(y)) for x,y in POINTS.findall(point_text)]
            assert len(set(pairs)) == len(pairs) == n
            assert not POINTS.sub('', point_text).strip(), (k,point_text)
            assert all(y*y == x*x*x + k for x,y in pairs)
            assert {(x,-y) for x,y in pairs} == set(pairs)
            points += n
            rows += 1
            for x, y in pairs:
                if x <= 0 or y <= 0:
                    continue
                if x >= 10**7:
                    high_points += 1
                for s, G in choices(gcd(x, 2*k)):
                    if (2*k) % (s**3 * G**2):
                        continue
                    assert x % (s*G) == 0
                    u = x // (s*G)
                    if u % 2 == 0:
                        continue
                    E = excess(u,G)
                    N = G*u**3
                    candidates += 1
                    positive += E > 0
                    if N >= 10**21:
                        high += 1
                        high_positive += E > 0
                        max_high = max(max_high,N)
                    if E * s**3 * G**2 == 2*k:
                        assert 2*y % (s*s*G) == 0
                        assert s * (2*y//(s*s*G))**2 == 2*(2*N+E)
                        found.append((N,E,G,s,k))
        print(i, digest, rows, points, high_points, candidates, positive, high, high_positive,
              len(found), flush=True)
    assert len(found) == len(set(f[0] for f in found))
    print("largest high candidate N", max_high)
    print("exact hits (N,E,G,s,k)", sorted(found))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prefix')
    main(parser.parse_args().prefix)
