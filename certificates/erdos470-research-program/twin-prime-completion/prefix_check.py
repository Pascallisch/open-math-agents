"""Depth-first support enumeration with independently rounded exact outer intervals."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from math import comb, prod
from pathlib import Path

def ceiling(a,b):
    return -(-a//b)

def solve(missing):
    rows = [json.loads(s) for s in Path(__file__).with_name("menu.jsonl").read_text().splitlines()]
    primes = [p for p,_ in rows]
    assert primes == sorted(primes)
    b = 3**6*13*1471**4*8125931461**2
    sig = 1093*14*sum(1471**j for j in range(5))*sum(8125931461**j for j in range(3))
    scale = 10**37
    info = [(p,p**12,(p**13-1)//(p-1)) for p in primes]
    counts = Counter()
    unresolved = []

    def test(low,high,bits):
        if high*1000 < 1999*scale:
            counts['low'] += 1
            return
        if low >= 2*scale:
            counts['high'] += 1
            return
        assert high < 2*scale, "interval crosses two"
        counts['central'] += 1
        lo,hi = Fraction(2*scale,2*scale-low),Fraction(2*scale,2*scale-high)
        err = Fraction(24,max(96,b*(2*scale-high)//scale))
        # If e=1 the interval for q is near theta-1. If e>=2 it is near theta.
        # Use 2002 as a uniform lower bound on the geometric sum for e>=2.
        singles = (lo-1-err,hi-1+err)
        higher = (lo-(1+err)/2002,hi)
        candidates = set()
        for l,h in (singles,higher):
            first = max(2001,ceiling(l.numerator,l.denominator))
            candidates.update(range(first+(first%2==0),int(h)+1,2))
        if not candidates:
            return
        chosen = [rows[i] for i in range(len(rows)) if bits>>i & 1]
        radical = prod(p for p,_ in chosen)
        outputs = sorted({1093}|{z for _,fs in chosen for z,_ in fs})
        for q in sorted(candidates):
            if q in {p for p,_ in chosen}:
                continue
            e1 = singles[0] <= q <= singles[1]
            e2 = q < hi and q >= lo-(1+err)/(q+1)
            if not (e1 or e2):
                continue
            counts['tested'] += 1
            viable = {(e,d) for e in (range(13) if e2 else [1]) for d in (6,12,18,24)}
            for z in outputs:
                if q%z == 0:
                    viable.clear()
                    break
                h = (z-1)//13
                lhs = pow(q,h,z)
                old = pow(2*b*pow(radical,-1,z),h,z)
                targets = {d:pow(d,h,z) for _,d in viable}
                viable = {(e,d) for e,d in viable if old*pow(lhs,e,z)%z == targets[d]}
                if not viable:
                    break
            if viable:
                unresolved.append((bits,q,sorted(viable)))

    def extensions(start,remaining,low,high,bits):
        # After the previous chosen index, choose the next after j omissions.
        # This visits each nonempty support once at its largest index.
        for i in range(start,min(len(rows),start+remaining+1)):
            p,den,num = info[i]
            l = low*num//den
            h = ceiling(high*p,p-1)
            newbits = bits|(1<<i)
            test(l,h,newbits)
            extensions(i+1,remaining-(i-start),l,h,newbits)

    low, high = sig*scale//b,ceiling(sig*scale,b)
    test(low,high,0)
    extensions(0,missing,low,high,0)
    total = counts['central']+counts['low']+counts['high']
    assert total == 1+sum(comb(77,j+1) for j in range(missing+1))
    return dict(missing=missing,counts=counts,total=total,unresolved=unresolved)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--missing',type=int,default=4)
    print(json.dumps(solve(ap.parse_args().missing)))
