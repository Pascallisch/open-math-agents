"""Direct finite checks for the proper divisor sums, initial thresholds and true equalities."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import json


def factors(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p,0) + 1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        result[n] = 1
    return result


def divisors(powers):
    return sorted(prod(row) for row in product(
        *[[p**i for i in range(e+1)] for p,e in powers.items()]))


def grid_check(a,b):
    ds = divisors({3:a,5:b})
    total = sum(ds[:-1])
    low = {2,7,11,22}
    reachable = bytearray([1])+bytearray(total)
    for d in ds[:-1]:
        for v in range(total,d-1,-1):
            if reachable[v-d]:
                reachable[v] = 1
    assert {v for v in range(total+1) if not reachable[v]} == low | {total-i for i in low}
    assert total-23 >= Fraction(4,5)*ds[-1]
    return len(ds)-1,total


def verify_equalities(rows):
    for row in rows:
        n, y, B, q, N = (row[key] for key in ('n','y','B','q','N'))
        assert N == n*y*B*q and q == row['k']*B-1
        exponents = {int(p):e for p,e in row['factors'].items()}
        assert all(factors(p)=={p:1} and isinstance(e,int) and e>0 for p,e in exponents.items())
        ds = divisors(exponents)
        assert ds[-1]==N and sum(ds)==row['sigma']==2*N+2*y*B
        omission=row['omission'][1]
        assert set(omission)<=set(ds[:-1]) and len(set(omission))==len(omission)
        assert sum(omission)==sum(ds[:-1])-N
        for p in exponents:
            assert sum(v for v in ds if N//p % v==0)<2*(N//p)
    assert len({s['N'] for s in rows})==len(rows)
    biggest=max(rows,key=lambda v:v['N'])
    print('Distinct primitive abundant semiperfect controls',len(rows),
          'largest N',biggest['N'],'sigma',biggest['sigma'])


if __name__=='__main__':
    for a,b in [(3,2),(4,2),(3,3),(4,3),(5,2)]:
        print('Proper rectangle',a,b,grid_check(a,b))
    assert Fraction(542,675)>=Fraction(4,5)
    assert Fraction(542,1240)*(2-Fraction(10,675))-Fraction(22,675)>Fraction(4,5)
    assert Fraction(542-22,2*675)==Fraction(52,135)
    for starter, end in [(1155,1146),(1365,1320)]:
        bits=1
        for d in divisors(factors(starter)):
            bits |= bits << d
        assert all((bits>>v)&1 for v in [0,1,*range(3,end+1)])
    for N in (945,7425):
        assert sum(divisors(factors(N)))-2*N==30 and N%27==0 and N%3==0
    folder=Path(__file__).resolve().parent
    verify_equalities(json.loads((folder/'equality-controls.json').read_text()))
