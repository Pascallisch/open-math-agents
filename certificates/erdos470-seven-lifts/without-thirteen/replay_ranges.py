"""Independently reconstruct the prime ranges, then run one published exponent-cover implementation."""
from argparse import ArgumentParser
from bisect import bisect, bisect_left
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import csv
import json
import subprocess


def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))


def ranges():
    exception=(3,11,17,19,23,29)
    strict=Fraction(json.loads((folder/'prefix-cores.json').read_text())['claimed_q_strict'])
    last=(strict.numerator-1)//strict.denominator
    # Trial division here is independent of the other enumeration's sieve.
    primes=[p for p in range(3,last+1,2) if gcd(p,455)==1 and prime(p)]
    found=[]
    def explore(prefix, start, top, bottom):
        left=7-len(prefix)
        if left==1:
            limit=last if prefix==exception else (2*bottom-1)//(2*bottom-top)
            stop=bisect(primes,min(last,limit))
            if start<stop:found.append((prefix,primes[start],primes[stop-1],stop-start))
            return
        for i in range(start,len(primes)):
            q=primes[i]
            if top*q**left<=2*bottom*(q-1)**left:break
            explore(prefix+(q,),i+1,top*q,bottom*(q-1))
    explore((),0,1,1)
    return found


folder=Path(__file__).resolve().parent
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--native',type=Path,help='compiled grouped_one program; default is the Python checker')
    args=parser.parse_args()
    with (folder/'support-ranges.tsv').open() as f:
        rows=[(tuple(map(int,x['six_primes'].split(','))),int(x['first_q']),int(x['last_q']),int(x['prime_count'])) for x in csv.DictReader(f,delimiter='\t')]
    assert rows==ranges()
    checker=None if args.native else run_path(str(folder.parents[1]/'erdos470-coprime-to-six/grouped_eight.py'))['check_range']
    for ps,lo,hi,count in rows:
        assert ps[3]>=19 and 19**4<2*18**4
        if args.native:
            result=subprocess.check_output([str(args.native.resolve()),*map(str,ps),str(lo),str(hi)],text=True).strip()
        else:
            result=dict(checker(ps,lo,hi))
        print(ps,lo,hi,result,flush=True)
    print('covered',len(rows),'six-prime prefixes and',sum(r[3] for r in rows),'possible seven-prime supports',flush=True)
