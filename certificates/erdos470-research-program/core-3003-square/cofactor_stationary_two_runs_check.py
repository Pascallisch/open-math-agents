"""Check complete old powers and the square-exponent subset at each two-run return."""
import argparse
import json
from fractions import Fraction
from functools import cache
from math import gcd, prod
from pathlib import Path
from sympy import factorint
from cofactor_stationary_edge_quotas import V, Y, X, K, character, primes


SCALE = 1 << 145


@cache
def cubic_witness(p):
    h = p*p+p+1
    d = gcd(h, X)
    if d > 1:
        return d
    if character(h) != 1:
        return h
    for divisor in factorint(h):
        d = int(divisor)
        if character(d) != 1:
            assert h % d == 0
            return d
    return 0


def exact_row(row, palette):
    i,a,j,b,delta,cap,*ends = row
    runs = [palette[i:i+a],palette[j:j+b]]
    assert ends == [runs[0][0],runs[0][-1],runs[1][0],runs[1][-1]]
    chosen = runs[0]+runs[1]
    k = len(chosen)
    assert j-i-a >= 2 and i >= 0 and j+b <= len(palette)
    numerator, denominator = prod(chosen),prod(p-1 for p in chosen)
    discrepancy = K*numerator - X*denominator
    result = dict(indices=[i,a,j,b], endpoints=ends,rank=k)
    if discrepancy <= 0:
        return result | dict(status='saturated below')
    d = Fraction(discrepancy,K*numerator)
    groups = [[p for p in group if not cubic_witness(p)] for group in runs]
    possible = set(groups[0]+groups[1])
    nmin=prod((p**(3 if p in possible else 5)-1)//(p-1) for p in chosen)
    bmin=prod(p**(2 if p in possible else 4) for p in chosen)
    result.update(cubic_eligible=list(map(len,groups)),
                  scaled_saturated_difference=d.numerator*SCALE//d.denominator)
    if K*nmin >= X*bmin:
        return result | dict(status='minimum above')
    # For e=2 use weight floor(SCALE/p^3). Union and Bonferroni bound all other effects.
    # An overestimate for the sum of contributions of every exponent >=4 suffices.
    high_error = Fraction(k*(k-1),2*V**6) + Fraction(1,K*V**6)
    # The rank bound k/V^5 is tiny enough, and keeps this integer comparison inexpensive.
    low_error = Fraction(k,V**5)
    lower = int(SCALE*(d-low_error)) - len(possible) - 1
    upper = int(SCALE*(d+high_error)) + 1
    result.update(subset_window=[lower,upper],eligible_inputs=groups)
    extremes=[]
    for group in groups:
        values=sorted(SCALE//p**3 for p in group)
        extremes.append([(sum(values[:s]), sum(values[len(values)-s:]))
                         for s in range(len(values)+1)])
    counts=[]
    for u,(amin,amax) in enumerate(extremes[0]):
        for v,(bmin,bmax) in enumerate(extremes[1]):
            if amin+bmin<=upper and amax+bmax>=lower:
                counts.append([u,v])
    return result | dict(status='subset counts' if counts else 'no square counts',counts=counts)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    src=parser.add_mutually_exclusive_group(required=True)
    src.add_argument('--receipt',type=Path)
    src.add_argument('--partial',type=Path)
    opt=parser.parse_args()
    if opt.receipt:
        hit=json.loads(opt.receipt.read_text())['hits']
    else:
        hit=[]
        for p in sorted(opt.partial.glob('*.txt')):
            for row in p.read_text().splitlines():
                if row.startswith('hit '):hit.append(list(map(int,row.split()[1:])))
    palette=primes(V+1,Y)
    print(json.dumps([exact_row(row,palette) for row in hit],separators=(',',':')))
