"""Verify the published high-q intervals and reconstruct their native counts."""
import argparse
import csv
from math import gcd,isqrt
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
A=16588800;B=16588957
FIELDS=['p','q_min','q_max','q_primes','admissible','product_order','product_discriminants','sum_residues','sum_direct']

def allowed(p):
    return gcd(p+1,B)==1 and all(p%t for t in range(2,isqrt(p)+1))

def endpoints(p):
    h=A*(p+1);g=B*p-h
    start=max(h//g+1,p+1,-(-(8*h+2)//(4*g-1)))
    # Bisection on the increasing range endpoint, using a doubling bracket independent of the C++ search.
    lo,hi=1,start
    while h*(hi+1)**3>B*p*hi**3:hi*=2
    while lo<hi:
        mid=(lo+hi+1)//2
        if h*(mid+1)**3>B*p*mid**3:lo=mid
        else:hi=mid-1
    assert h*(lo+1)**3>B*p*lo**3 and h*(lo+2)**3<=B*p*(lo+1)**3
    return start,lo

def parse_products(lines,p,lo,hi):
    m=re.fullmatch(r'Total (\d+) (\d+) (\d+) primes (\d+) admissible (\d+) invertible (\d+) in-order products (\d+) discriminants (\d+) odd completions (\d+)',lines[-1])
    assert m and tuple(map(int,m.groups()[:3]))==(p,lo,hi) and int(m[9])==0
    assert all(s.startswith('Chunk ') for s in lines[:-1])
    return int(m[4]),int(m[5]),int(m[7]),int(m[8])

def parse_sums(lines,p,lo,hi):
    assert len(lines)==1 and lines[0].startswith('TOTAL ')
    x,l,h,n,k,hard,direct,sums,hits=map(int,lines[0].split()[1:])
    assert (x,l,h,hard,hits)==(p,lo,hi,0,0)
    return n,k,sums,direct

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first',type=int,default=105667);parser.add_argument('--last',type=int,default=111999)
    parser.add_argument('--ledger-only',action='store_true',help='Check coverage and aggregate the ledger without rerunning the native verifiers.')
    args=parser.parse_args();assert __debug__ and 105667<=args.first<=args.last<=111999
    with (HERE/'high-q-338.csv').open() as f:
        rd=csv.DictReader(f);assert rd.fieldnames==FIELDS
        ledger=[{k:int(v) for k,v in row.items()} for row in rd]
    assert [row['p'] for row in ledger]==[p for p in range(105667,112000) if allowed(p)]
    low,high=args.first,args.last
    ct=dict(p=0,q_integers=0,q_primes=0,admissible=0,product_order=0,product_discriminants=0,sum_residues=0,sum_direct=0)
    for row in ledger:
        p=row['p'];lo,hi=endpoints(p)
        assert (row['q_min'],row['q_max'])==(lo,hi)
        if not low<=p<=high:continue
        assert lo<=hi and 0<=row['admissible']<=row['q_primes']<=hi-lo+1
        if not args.ledger_only:
            def run(name):
                return subprocess.check_output([str(HERE/name),str(p),str(lo),str(hi)],text=True).splitlines()
            n,k,order,dsq=parse_products(run('check_unique_product'),p,lo,hi)
            n2,k2,ns,nd=parse_sums(run('check_sums'),p,lo,hi)
            assert (n,k)==(n2,k2)
            assert (n,k,order,dsq,ns,nd)==tuple(row[t] for t in FIELDS[3:])
        ct['p']+=1;ct['q_integers']+=hi-lo+1
        for key in FIELDS[3:]:ct[key]+=row[key]
    print('Ledger only' if args.ledger_only else 'Both native verifiers complete',low,high,ct)

if __name__=='__main__':main()
