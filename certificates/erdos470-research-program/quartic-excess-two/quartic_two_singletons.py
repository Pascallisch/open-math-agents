"""Exact small-coefficient elimination and rank requirements at the value 48."""
import json
import math
import sys
from fractions import Fraction
from sympy import primerange, factorint

sys.set_int_max_str_digits(100000)

def small_coefficients(maximum):
    rows=[]
    for u in range(2,maximum+1,2):
        for w in range(u+2,maximum//(2*u)+1,2):
            for k in range(2,maximum//(u*w)+1,2):
                # For any genuine prime r above the finitely many moduli below.
                period=math.lcm(8*3**2*u*w, 5)
                feasible=[]
                mod_filter=math.lcm(2,3,5)
                for r in range(1,period+1,2):
                    a=u*r-1; b=w*r-1
                    if math.gcd(r*a*b,mod_filter)>1:
                        continue
                    z=k*r-u-w
                    T=z*r-1
                    d,rem=divmod(2*(z*(u+w)-k),u*w)
                    if rem:
                        continue
                    # As N is odd of E=2, gcd(N,sigma(N))=1.
                    factors=math.gcd(T*a*b,(a+1)*(b+1)*(2*T-d))
                    if math.gcd(factors,mod_filter)>1:
                        continue
                    # Sigma(T) odd requires T square, so test small square residues.
                    if d%2 and any(T%m not in {v*v%m for v in range(m)} for m in (8,9,5)):
                        continue
                    feasible.append(r)
                rows.append((k*u*w,u,w,k,period,len(feasible),min(feasible,default=None)))
    return sorted(rows)

def height():
    primes=[int(p) for p in primerange(7,50000) if p%5 in (1,4)]
    def lower_rank(index):
        a=Fraction(1)
        for k,p in enumerate(primes,1):
            old=a
            a*=Fraction(p,p-1)
            if a>=index:
                # one exponent is odd and all others are positive even.
                M=math.prod(primes[:k-1])**2*p
                return k,p,M,old
        raise RuntimeError("extend prime list")
    k0,p0,M0,_=lower_rank(Fraction(7,4))
    V0=math.isqrt((M0+5)//144)
    k,p,M,S=lower_rank(2-Fraction(1,4*V0))
    U=math.isqrt((M+5)//144)
    x=next(p for p in primes if p%120==91 and p<20000
           and (p+1)%121!=0 and all(q in (2,11) or pow(22,(q-1)//2,q)==1 for q in factorint(p+1)))
    return dict(bootstrap_rank=k0,bootstrap_last=p0,bootstrap_v_lower_digits=len(str(V0)),
                rank=k,rank_last=p,previous_rank_upper_times_10_9=math.ceil(S*10**9),
                v_lower_digits=len(str(U)),T_lower_digits=len(str(M)),N_lower_digits=len(str(3*M*M)),
                least_locally_allowed_exceptional_prime=x)

if __name__=="__main__":
    print(json.dumps(dict(rows=small_coefficients(56),height=height()),indent=2))
