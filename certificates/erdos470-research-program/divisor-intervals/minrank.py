"""All 22-prime supports at E=138 and mixed exponents with one unrestricted coordinate."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def primes_to(n):
    return [v for v in range(2,n+1) if all(v%d for d in range(2,isqrt(v)+1))]


def geometric(q,e):
    return (q**(e+1)-1)//(q-1)


def finish(n,s,q,A=55,B=48,H=23):
    u=B*q*s-A*n*(q-1)
    v=B*s+H*(q-1)
    if u<=0 or v%u:
        return None
    z=v//u
    if z<=1:
        return None
    e=0
    while z%q==0:
        z//=q
        e+=1
    return e if z==1 else None


def supports():
    ordered=[61,113,131]+[q for q in primes_to(250) if q>138]
    rate=prod(Fraction(q,q-1) for q in ordered[:21])
    cap=Fraction(55,48)/(Fraction(55,48)-rate)
    assert 247<cap<248
    return [qs for qs in combinations([q for q in ordered if q<cap],22)
            if 48*prod(qs)>55*prod(q-1 for q in qs)]


def row(qs, free, ceiling):
    m=prod(qs)
    remaining=[p for p in qs if p!=free]
    allowed=[]
    for p in remaining:
        powers=[(p**e,geometric(p,e)) for e in range(1,ceiling+1)
                if gcd(geometric(p,e),m*55*23)==1]
        if not powers:
            return 0,0,[]
        allowed.append(powers)
    lower=[(1,1)]*(len(allowed)+1)
    upper=lower.copy()
    for i in reversed(range(len(allowed))):
        for bound,which in [(lower,0),(upper,-1)]:
            n,s=bound[i+1]
            qe,sq=allowed[i][which]
            bound[i]=(qe*n,sq*s)
    nodes=leaves=0
    hits=[]
    def visit(i,n,s):
        nonlocal nodes,leaves
        nodes+=1
        nl,sl=lower[i]
        nu,su=upper[i]
        # Monotone normalized equation 48 I(U) -55-23/U.
        if 48*s*sl*(free+1)>55*n*nl*free+23:
            return
        if 48*s*su*free<=55*n*nu*(free-1):
            return
        if i==len(allowed):
            leaves+=1
            e=finish(n,s,free)
            if e is not None:
                hits.append((n,free,e))
            return
        for power,gs in allowed[i]:
            visit(i+1,n*power,s*gs)
    visit(0,1,1)
    return nodes,leaves,hits


def main():
    # Plant e=7 using a genuinely large free power and a positive affine shift.
    n=7*11**2
    s=8*133
    q=13
    j=48*s*geometric(q,7)-55*n*q**7
    assert j>0 and finish(n,s,q,H=j)==7
    for qs in supports():
        total=leaves=0
        for q in qs:
            n,m,hits=row(qs,q,3)
            total+=n
            leaves+=m
            if hits:
                raise ArithmeticError(('candidate',hits))
        print('22 bases ending',qs[-1],'exponents <=3 except any one unbounded;',
              'free-prime choices',len(qs),'visited',total,'terminal divisions',leaves,'solutions 0',flush=True)


if __name__=='__main__':
    main()
