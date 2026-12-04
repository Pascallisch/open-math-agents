"""Verify integer inequalities and a mixed-height divisor-bag control for rank 410."""
from itertools import product
from math import prod
import json

from cofactor_normalized_divisors import divisors, subsets, gaps
from cofactor_pair_window import run as rank_window


def control():
    v=315
    d=divisors(v)[:-1]
    s=sum(d)
    q=[307,311,313,317,331,337,347,349,353,359]
    exponents=[1,2,1,2,1,1,2,1,1,2]
    p,r=q[0],q[-1]
    lo=min(v,p)+7
    offsets=sorted((v,p,r,v+p,v+r,p+r))
    assert max(y-x for x,y in zip(offsets,offsets[1:]))<=s-13
    coins=d+[v,p,r]
    bits=1
    for t in sorted(coins):
        bits|=bits<<t
    def central(bits,total):
        mask=(1<<(total-2*lo+1))-1
        return (bits>>lo)&mask==mask
    assert central(bits,sum(coins))
    for t in q[1:-1]:
        assert t<=sum(coins)-2*lo+1
        coins.append(t)
        bits|=bits<<t
    for t in d[1:]:
        for small in q:
            c=t*small
            assert c<=sum(coins)-2*lo+1
            coins.append(c)
            bits|=bits<<c
    total=sum(coins)
    assert central(bits,total) and total==v+s*(1+sum(q))
    monomials=sorted(prod(choice) for choice in product(*([p**i for i in range(e+1)]
                                                          for p,e in zip(q,exponents))))
    for m in monomials:
        if m==1 or m in q:
            continue
        assert total-2*lo+1>=3*m
        total+=s*m
    n=v*monomials[-1];sigma=(v+s)*sum(monomials);excess=sigma-2*n
    assert lo<=excess<=total-lo
    return dict(V=v,bases=q,exponents=exponents,monomial_groups=len(monomials),
                lower=lo,old_interval_bitset=True,abundant_control_digits=len(str(n)))


def main():
    bounds=rank_window()
    x,y=bounds['first_fresh_prime_at_least'],bounds['all_fresh_primes_at_most']
    v=3003**2
    ds=divisors(v);d=ds[:-1];s=sum(d);sigma=s+v
    assert not gaps(subsets(ds),819) and sigma%819==v%819==0
    assert (x,y)==(9001561,14675016)
    # 410 total primes, at least 409 above K.  All are in residue ±1 mod 6.
    assert (3*409-1)>=v-s+13 and s-13+1+3*408-1>v
    assert y-min(x,v)<s-13 and v+s-13>y
    tau=0
    for coin in d:
        if tau:
            assert coin<=tau+3<=4*tau
        tau+=coin
    assert tau==s and 410*x-4*y>v-s+13
    base_margin=(5*s-3*y)*x*x-(v+13)*y
    replacement_margin=(406*s*x-3*y*y)*x*x-(v+13)*y*y
    assert base_margin>0 and replacement_margin>0 and y<x*x
    assert 3*s-21>sigma and v+7<sigma
    print(json.dumps(dict(rank_window=[x,y],old_maximum_gap=3,min_fresh=411,
                          minimum_total_rank=415,degree_two_margin=base_margin,
                          replacement_margin=replacement_margin,control=control()),
                     separators=(',',':')))


if __name__=='__main__':
    main()
