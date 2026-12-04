"""Independent three-way cover. Certify sharp deficient-core margins and optional witnesses."""
import argparse
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from hashlib import sha256


def audit(cap, table, check_excess_two=False):
    ps = tuple(n for n in range(3,cap+1,2) if all(n%d for d in range(2,isqrt(n)+1)))
    def factor_sums(n):
        result = []
        for p in ps:
            block = 1
            while n%p==0:
                n //= p
                block = 1+p*block
            result.append(block)
        assert n == 1
        return result
    certified = set()
    if table:
        for line in table.read_bytes().splitlines():
            n,*coins = map(int,line.split())
            assert n not in certified and n>1 and n%2
            sigma = prod(factor_sums(n))
            assert sum(coins)==sigma-2*n>0
            assert len(set(coins))==len(coins) and all(0<d<n and n%d==0 for d in coins)
            certified.add(n)
    matched = set()
    counts = [0,0,0]
    best_n, best_d = 1,1
    def check_ancestor(n, sigma):
        if not table:
            return
        blocks=factor_sums(n)
        for p,block in zip(ps,blocks):
            constant=sigma//block
            while block>1 and constant*(block-1)>=2*n:
                n//=p
                block=(block-1)//p
            sigma=constant*block
        assert n in certified or sigma==2*n, n
        if sigma>2*n:
            matched.add(n)
    def cover(n,sigma,un,ud,free):
        nonlocal best_n,best_d
        if sigma>=2*n:
            if check_excess_two:
                assert sigma != 2*n+2, n
            counts[0]+=1
            check_ancestor(n,sigma)
            return
        if un<2*ud:
            counts[1]+=1
            if un*best_d>ud*best_n:
                best_n,best_d=un,ud
            return
        assert free, (n, sigma)
        counts[2]+=1
        # Split the least current prime power into two finite levels and an infinite tail.
        head=min(free)
        rest=tuple(slot for slot in free if slot != head)
        nextpow,p=head
        block=(nextpow-1)//(p-1)
        constant=sigma//block
        cover(n,sigma,un*(nextpow-1),ud*nextpow,rest)
        top=nextpow*p
        cover(n*p,constant*(p*block+1),un*(top-1),ud*top,rest)
        cover(n*p*p,constant*(p*p*block+p+1),un,ud,rest+((top*p,p),))
    cover(1,1,prod(ps),prod(p-1 for p in ps),tuple((p,p) for p in ps))
    margin=2-Fraction(best_n,best_d)
    assert margin>0 and (not table or matched==certified)
    print('prime ceiling',cap,'deficient gap',margin,'abundant or perfect / deficient / split boxes',counts)
    if table:
        print('individually certified primitive divisors',len(matched),'SHA256',sha256(table.read_bytes()).hexdigest())

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cap',type=int)
    parser.add_argument('table',type=Path,nargs='?')
    parser.add_argument('--check-excess-two',action='store_true')
    args=parser.parse_args()
    audit(args.cap,args.table,args.check_excess_two)
