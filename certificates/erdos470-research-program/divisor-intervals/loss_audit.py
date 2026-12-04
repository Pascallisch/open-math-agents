"""Independent finite outer cover. Add certified log intervals and test all exponent tails."""
from fractions import Fraction
from math import prod, isqrt, gcd
from itertools import combinations

SCALE=2**192


def log_bounds(x):
    """Outward enclosure of -log(1-x) times SCALE by a rational positive series."""
    assert 0<=x<1
    v=x
    subtotal=Fraction(0)
    for k in range(1,27):
        subtotal+=v/k
        v*=x
    lower=subtotal*SCALE
    upper=(subtotal+v/(27*(1-x)))*SCALE
    return lower.numerator//lower.denominator, -(-upper.numerator//upper.denominator)


def audit(primes, plant=False):
    product=prod(primes)
    rate=Fraction(product,prod(p-1 for p in primes))
    lower_target=log_bounds(1-(55+Fraction(23,product))/(48*rate))[0]
    upper_target=log_bounds(1-Fraction(55,48)/rate)[1]
    rows=[]
    for p in primes:
        choices=[]
        s=1
        for e in range(1,10):
            s=s*p+1
            if all(s%r for r in (*primes,5,11,23)):
                choices.append((e,log_bounds(Fraction(1,p**(e+1)))))
        # Full real interval for e>=10 even if some high exponents are impossible.
        choices.append((10,(0,log_bounds(Fraction(1,p**11))[1])))
        rows.append(choices)
    if plant:
        lower_target=sum(cs[0][1][0] for cs in rows)
        upper_target=sum(cs[0][1][1] for cs in rows)
    schedule=sorted((e,j,bounds,cs[i+1][1][1]) for j,cs in enumerate(rows)
                    for i,(e,bounds) in enumerate(cs[:-1]))
    stack=[(0,0,0,sum(cs[0][1][1] for cs in rows))]
    visited=left=0
    while stack:
        i,decided,lo,hi=stack.pop()
        visited+=1
        if lo>upper_target or hi<lower_target:
            continue
        while i<len(schedule) and decided&(1<<schedule[i][1]):
            i+=1
        if i==len(schedule):
            left+=1
            if plant:break
            continue
        _,j,(lb,ub),next_max=schedule[i]
        stack.append((i+1,decided,lo,hi-ub+next_max))
        stack.append((i+1,decided|(1<<j),lo+lb,hi))
    return visited,left


def main():
    # A 22nd prime >=251 cannot close the index, even with the best other 21.
    ps=[61,113,131]+[q for q in range(139,252,2) if all(q%d for d in range(2,isqrt(q)+1))]
    def maxindex(qs):return Fraction(prod(qs),prod(q-1 for q in qs))
    assert maxindex(ps[:21]+[251])<Fraction(55,48)
    for qs in combinations(ps[:-1],22):
        if maxindex(qs)<=Fraction(55,48):
            continue
        nodes,left=audit(qs)
        print('support omitted',set(ps[:-1])-set(qs),'branch nodes visited',nodes,
              'survivors',left,'all exponents >=10 enclosed',flush=True)
        assert left==0
        assert audit(qs,True)[1]==1
        print('planted interval hit recovered',qs[-1],flush=True)


if __name__=='__main__':main()
