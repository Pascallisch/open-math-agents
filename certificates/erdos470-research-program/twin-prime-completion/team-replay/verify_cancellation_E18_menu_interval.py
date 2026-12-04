"""Verify every factor, the saturated envelope and the lifting interval for variable exponents."""
import json
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path


HERE=Path(__file__).parent
B_FACTORS={3:6,13:1,1471:4,8125931461:2}
S_FACTORS={2:1,3:1,5:1,7:2,461:1,691:1,1093:1,2941691:1,3144322005571215523:1}


def geom(p,e):
    return (p**(e+1)-1)//(p-1)


def since(x,scale):
    return x.numerator*scale//x.denominator,-(-x.numerator*scale//x.denominator)


def main():
    menu=[json.loads(x) for x in (HERE/'cancellation-E18-thirteen-six-blocks.jsonl').read_text().splitlines()]
    raw_cards=dict(json.loads(x) for x in (HERE/'cancellation-E18-menu-prime-cards.jsonl').read_text().splitlines())
    @cache
    def prime(n):
        if n<1000:
            assert n>=2 and all(n%d for d in range(2,isqrt(n)+1))
            return
        fs=raw_cards[n]
        assert all(1<q<n and e>0 for q,e in fs)
        assert prod(q**e for q,e in fs)==n-1
        for q,e in fs:
            prime(q)
            assert any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1 for a in range(2,250))
    for p in set(B_FACTORS)|set(S_FACTORS):prime(p)
    B=prod(p**e for p,e in B_FACTORS.items())
    S=prod(geom(p,e) for p,e in B_FACTORS.items())
    assert S==prod(p**e for p,e in S_FACTORS.items())
    ps=[p for p,_ in menu]
    assert len(ps)==len(set(ps))==77 and ps==sorted(ps)
    output=Counter(S_FACTORS)
    cards=0
    for p,ff in menu:
        prime(p)
        assert p not in B_FACTORS and S%p and p%13!=1
        assert prod(l**e for l,e in ff)==geom(p,12)
        for l,e in ff:
            prime(l)
            assert l%13==1 and p%l!=1 and pow(p,13,l)==1
            output[l]+=e
            cards+=1
    assert not set(output)&(set(B_FACTORS)|set(ps))-{3}
    for l,e in output.items():
        if l<=3:continue
        m=l**e;phi=m//l*(l-1)
        assert pow(12*pow(B,-1,m),phi//gcd(12,phi),m)==1
    Istrict=Fraction(S,B)*prod(Fraction(geom(p,12),p**12) for p in ps)
    Isat=Fraction(S,B)*prod(Fraction(p,p-1) for p in ps)
    goal=2-Fraction(24,B)
    strict_budget=since(Istrict/goal-1,10**12)[1]
    sat_budget=since(Isat/goal-1,10**12)[1]
    assert strict_budget==sat_budget==6694123509
    must=[p for p in ps if Isat*Fraction(p-1,p)<goal]
    assert must==[11,37,43,59,73,109]
    first32=Fraction(S,B)*prod(Fraction(geom(p,12),p**12) for p in ps[:32])
    first33=first32*Fraction(geom(ps[32],12),ps[32]**12)
    assert first32<2<first33<Isat<Fraction(1007,500)
    base={3:6,11:12,13:1,37:12}
    M=prod(p**e for p,e in base.items())
    subset_sum=prod(geom(p,e) for p,e in base.items())
    ds=sorted(prod(v) for v in product(*[[p**j for j in range(e+1)] for p,e in base.items()]))
    assert ds[-1]==M and sum(ds)==subset_sum
    pivot=next(i for i,d in enumerate(ds) if d>2000)
    small=ds[:pivot]
    bits=1
    for d in small:bits|=bits<<d
    lo=36;hi=sum(small)-lo;ones=(1<<(hi-lo+1))-1
    assert bits>>lo&ones==ones and not (bits>>(lo-1)&1)
    initial=(lo,hi)
    for d in ds[pivot:-1]:
        assert d<=hi-lo+1
        hi+=d
    assert hi==subset_sum-M-lo
    assert hi-lo+1>=lo*max(11**13,37**13,*B_FACTORS,*ps)
    assert Fraction(hi,subset_sum)>Fraction(9,20)>1-2/Isat
    broad_example=(S*geom(11,25)-2*B*11**25)%32760
    assert broad_example!=(-24)%32760
    out=dict(seed=B,sigma=S,menu_inputs=len(ps),individual_output_prime_entries=cards,
             distinct_total_output_primes=len(output),nontrivial_multiplicities={l:e for l,e in output.items() if e>1},
             verified_Lucas_cards=len(raw_cards),forced=must,strict_I_over_10_to_18=since(Istrict,10**18),
             saturated_I_over_10_to_18=since(Isat,10**18),rounding_budgets=[strict_budget,sat_budget],
             first32_over_10_to_18=since(first32,10**18),first33_over_10_to_18=since(first33,10**18),
             interval_base=M,interval_sigma=subset_sum,initial_divisors=small,initial_interval=initial,
             all_proper_interval=[lo,hi],expanded_scale_ceiling=37**13,
             e25_excess_residue_mod32760=broad_example)
    print(json.dumps(out,separators=(',',':')))


if __name__=='__main__':
    main()
