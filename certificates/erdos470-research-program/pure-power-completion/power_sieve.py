"""Test the exact common-divisor-sum congruence on A=B*T^L. Requires SymPy."""
import argparse
from math import gcd, prod

from sympy import factorint


def geometric(p, length):
    return (p**length-1)//(p-1)


def common_divisor(B, L):
    assert B>0 and L>0
    return prod(geometric(int(p),gcd(int(e)+1,L)) for p,e in factorint(B).items())


def valuation(n,p):
    assert n!=0
    exponent=0
    while n%p==0:
        n//=p
        exponent+=1
    return exponent


def local_possible(B,L,D,p,k):
    modulus=p**k
    if D%modulus==0:
        return True
    a,b=valuation(2*B,p),valuation(D,p)
    if a>b or (b-a)%L:
        return False
    m=k-b
    unit_modulus=p**m
    unit=(D//p**b)*pow(2*B//p**a,-1,unit_modulus)%unit_modulus
    if p==2:
        if L%2:
            return True
        return unit%(2**min(m,valuation(L,2)+2))==1
    phi=(p-1)*p**(m-1)
    return pow(unit,phi//gcd(phi,L),unit_modulus)==1


def obstructions(B,L,D):
    G=common_divisor(B,L)
    return G,[(int(p),int(k)) for p,k in factorint(G).items()
              if not local_possible(B,L,D,int(p),int(k))]


def controls():
    checks=0
    for p,k in ((2,1),(2,2),(2,3),(2,5),(3,1),(3,3),(5,2),(7,2)):
        mod=p**k
        for B in range(1,21):
            for L in range(1,11):
                image={2*B*pow(t,L,mod)%mod for t in range(mod)}
                for D in range(mod):
                    assert local_possible(B,L,D,p,k)==(D in image)
                    checks+=1
    for B in (45,63,75,105,121,945,1365):
        bases=list(map(int,factorint(B)))
        for L in (1,2,3,4,6,12):
            G=common_divisor(B,L)
            generators=[]
            for mask in range(1<<len(bases)):
                T=prod(p for i,p in enumerate(bases) if mask>>i&1)
                gens=prod(geometric(p,int(e)+1+L*(T%p==0)) for p,e in factorint(B).items())
                generators.append(gens)
            assert G==gcd(*generators)
    print("Exhaustive local-congruence checks:",checks)
    for B in (9*313*75967**10,9*313*2137**4*3456227**2):
        G,bad=obstructions(B,312,8)
        print("seed",B,"common divisor",G,"obstructing prime powers",bad)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('values',nargs='*',type=int,metavar='integer')
    args=ap.parse_args()
    if args.values:
        if len(args.values)!=3:
            ap.error('supply B, L and D, or leave all three empty to run the checks')
        B,L,D=args.values
        if B<1 or L<1:
            ap.error('B and L must be positive')
        G,bad=obstructions(B,L,D)
        print("G =",G,"local obstructions =",bad)
    else:
        controls()
