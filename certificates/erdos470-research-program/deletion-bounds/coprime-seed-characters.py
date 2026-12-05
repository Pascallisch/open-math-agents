"""Rational and modular controls for the deficient-prefix tests at coprime 3,5 seeds."""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def character(n, ell):
    value = pow(n, (ell-1)//2, ell)
    return -1 if value == ell-1 else value


def order(base, ell):
    n = 1
    while pow(base, n, ell) != 1:
        n += 1
    return n


def first_progression(residue, modulus, eight, lower):
    assert modulus % 2 and gcd(residue, modulus) == 1 and eight % 2
    first = next(x for x in range(residue % modulus, 8*modulus, modulus) if x % 8 == eight)
    step = 8*modulus
    first += max(0, (lower - first)//step + 1)*step
    while not prime(first):
        first += step
    assert first > lower
    return first


def sigma35(a,b):
    return ((3**(a+1)-1)//2) * ((5**(b+1)-1)//4)


def small_seeds():
    for a,b,s,moduli in [(4,2,1,(121,31)), (5,2,3,(7,13,31)), (5,4,3,(7,11,13,71))]:
        h, sig = 3**a * 5**b, sigma35(a,b)
        assert gcd(h,sig) == 1 and sig < 2*h and all(sig % m == 0 for m in moduli)
        residues = {m: {(2*s*x*x) % m for x in range(m)} for m in moduli}
        parity = (lambda d: d % 2 == 1) if s==1 else (lambda d: d % 8 == 2)
        low = (7,11) if s==1 else (2,22)
        for e in low:
            witnesses = [m for m in moduli if (-e) % m not in residues[m]]
            if not parity(-e):
                witnesses.append(8)
            assert witnesses
            print("fringe excluded", h, e, "witness moduli", witnesses)
        mod_primes = [p for p in range(3,max(moduli)+1,2) if prime(p) and sig%p==0]
        barred = [p for p in mod_primes if gcd(p,h)==1 and sig*(p*p+p+1) >= 2*h*p*p]
        possible = [d for d in range(1,10001) if parity(d)
                    and all(d % m in residues[m] for m in moduli)]
        d = next(d for d in possible if gcd(d,prod(barred))==1)
        full_mod = prod(moduli)
        root = next(x for x in range(1,2*full_mod,2) if (2*s*x*x-d) % full_mod == 0)
        threshold = sig-h-45
        minimum = Fraction(d*(h-d-45),2*h)
        rank = minimum.numerator // minimum.denominator + 1
        assert (h,d,rank,threshold) in ((2025,7,4,1681),(6075,34,17,5164),(151875,314,157,132364))
        print("kernel",s,"seed",h,"sigma",sig,"first modular d",possible[0],
              "abundance-barred primes",barred,"first surviving d",d,
              "root modulo",full_mod,root,"rank",rank,"strict prime threshold",threshold)


def square_dirichlet():
    for t in (3,5,7,9):
        odd_mod = prod(p for p in range(3,max(3,t)+1,2) if prime(p))
        ell = first_progression(-1,odd_mod,3,max(t,5))
        ord3 = order(3,ell)
        assert ord3 % 2 and all(character(2*d,ell)==-1 for d in range(1,t+1,2))
        a = lcm(5,ord3)-1
        b = 2
        h, sig, d0 = 3**a * 5**b, sigma35(a,b), 2*((t+1)//2)+1
        assert sig % ell == sig % 121 == 0 and gcd(sig,h)==1 and h>d0*(d0+45)
        print("square CRT",t,"odd modulus",odd_mod,"ell",ell,"order",ord3,
              "a b",a,b,"minimum large primes",(d0+1)//2)


def wheel_at_314():
    k, h, defect = 157, 151875, 314
    assert Fraction(315*(h-315-45),2*h)>k
    total = sum(30*(i//8)+2*(i%8)+1 for i in range(k))
    runs = [[i for i in range(1,601) if gcd(a+i,30)==1][:k] for a in range(30)]
    assert total==45131 and min(map(sum,runs))>=total and all(len(rr)==k for rr in runs)
    assert (defect+45)**2 < h-defect-45
    coefficient=k*(defect+46)-total+k
    assert coefficient==11546 and 2*coefficient<k*k
    print("wheel at deficiency 314, rank rejected",k,"offset lower sum",total,
          "exact minimum",min(map(sum,runs)),"greatest last offset",max(r[-1] for r in runs),
          "second-order coefficients",coefficient,Fraction(k*k,2),"forced rank at least",k+1)


def kernel_dirichlet():
    # Also exercise the single-prime, gcd-independent tests at both valuations.
    for s,v in [(3,2),(7,3),(15,3)]:
        t = 7
        odd_mod = prod(p for p in range(3,max(s,t)+1,2) if prime(p) and (s%p==0 or p<=t))
        residue = 1 if v==2 else 2
        ell = first_progression(residue,odd_mod,7,max(s,t))
        dmod = 8 if v==2 else 16
        ds = [d for d in range(1,t+1) if (d-(2*s-2**v))%dmod==0]
        assert ds and all(character(2*s*d,ell)==-1 for d in ds)
        print("unrestricted kernel CRT",s,"v2 sigma",v,"ell",ell,"deficiencies",ds)
    # The director's variant with u excluded from the divisor sum.
    ell0 = first_progression(-1,3*7*11,7,22)
    ell1 = next(p for p in range(7,2000,8) if p>5 and p%3==1 and p%5==4 and prime(p))
    a = lcm(2,order(3,ell0),order(3,ell1))-1
    assert (ell0,ell1,a)==(1847,79,5537)
    assert all(character(-6*e,ell0)==-1 for e in (2,7,11,22))
    assert all(character(6*d,ell1)==-1 for d in (1,2,4,5))
    assert sigma35(a,2)%ell0==sigma35(a,2)%ell1==0 and a%4==1
    assert character(5,31)==1 and character(5,23)==-1
    print("u=3 two auxiliaries",ell0,ell1,"orders",order(3,ell0),order(3,ell1),
          "a b",a,2,"u=5 incorrect/corrected symbols",character(5,31),character(5,23))


if __name__=="__main__":
    small_seeds()
    wheel_at_314()
    square_dirichlet()
    kernel_dirichlet()
