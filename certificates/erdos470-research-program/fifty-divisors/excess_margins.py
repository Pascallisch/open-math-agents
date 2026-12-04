"""Bound the abundancy of a two-exception unitary divisor of a hypothetical witness."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod, isqrt
from pathlib import Path
import sys,json
from cover_boxes import prime,bins,upper_index

def progression_bound(rows,excesses):
    factors=[dict(v['factors']) for v in rows]
    cert=[int(v['n']) for v in rows]
    mersennes=[3,7,31,127,8191,131071,524287]
    # Check the independent enumeration of all possible Mersenne lengths through 31.
    assert [n for j in range(2,32) if prime(n:=(1<<j)-1)]==mersennes+[2147483647]
    high=F(1<<31,(1<<31)-1)**2
    full=high*prod(F(v+1,v) for v in mersennes)
    cut=F(199,100)
    assert max(full*F(3,4)*F(3,2),full*F(5,4),full*F(11,10)**2)<cut
    maximum={e:cut for e in excesses}
    peak={e:None for e in excesses}
    for p in (3,5,7):
        J=full*(F(p,p+1) if p in mersennes else 1)*upper_index(p,None)
        assert J*F(1001,1000)<cut
        for q in range(p+2,1001,2):
            if not prime(q):continue
            if J*upper_index(q,None)*(F(q,q+1) if q in mersennes else 1) <= cut:
                continue
            menu=[k for k in mersennes if k not in (p,q)]
            for j in range(len(menu)+1):
                for chosen in combinations(menu,j):
                    m=prod(chosen)
                    sat=high*prod(F(v+1,v) for v in chosen)
                    if sat*upper_index(p,None)*upper_index(q,None)<=cut:
                        continue
                    for (a,A),(b,B) in product(bins(p,factors),bins(q,factors)):
                        if any(m*p**a*q**b%v==0 for v in cert): continue
                        total=sat*upper_index(p,A)*upper_index(q,B)
                        if total<=min(maximum.values()):continue
                        for E in excesses:
                            if total<=maximum[E]:continue
                            avoid=prod(k for k in (*chosen,p,q) if E%k)
                            def best(base,lo,hi):
                                if hi is None:return upper_index(base,None)
                                for i in range(hi,lo-1,-1):
                                    if gcd((base**(i+1)-1)//(base-1),avoid)==1:
                                        return upper_index(base,i)
                                return F(0)
                            bound=sat*best(p,a,A)*best(q,b,B)
                            if bound>maximum[E]:
                                maximum[E]=bound
                                peak[E]=(p,q,chosen,(a,A),(b,B))
    result=[]
    for e,u in maximum.items():
        assert u<2
        threshold=2/(2-u)
        bound=(threshold.numerator-1)//threshold.denominator
        result.append(dict(excess=e,upper=str(u),gap=str(2-u),max_prime=bound,
                           max_repeated_mersenne_base=isqrt(bound),box=peak[e]))
    return result

if __name__=='__main__':
    x=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps(progression_bound(x['certificates'],[2,6,10,18,22,138,150]),indent=2))
