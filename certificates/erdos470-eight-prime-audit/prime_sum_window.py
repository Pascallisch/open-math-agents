"""Exhaust the prime-sum alternatives through a given first-prime offset."""
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt
import sys


M = 815634435
S = 2*M-6
H = (-8,-4,-2,2)


def prime_table(low, high):
    marks = bytearray(b'\1')*(high-low+1)
    small = bytearray(b'\1')*(isqrt(high)+1)
    for p in range(2,len(small)):
        if not small[p]:
            continue
        small[p*p::p] = bytes(max(0,(len(small)-p*p+p-1)//p))
        begin = (-low)%p
        marks[begin::p] = bytes((len(marks)-begin+p-1)//p)
    return marks


def terminal(core, total, excess, minimum, counts):
    deficit = 2*core-total
    assert deficit > 0
    # Distinct odd t,w imply 4 | (t+1)(w+1).
    g = gcd(2*core,4*total)
    if excess%g:
        return
    counts['projected'] += 1
    modulus = 4*total//g
    residue = (-excess//g)*pow(2*core//g,-1,modulus)%modulus
    first = minimum*minimum + (residue-minimum*minimum)%modulus
    t = max(minimum,total//deficit+1)
    diagonal = (total+isqrt(total*(total+deficit)-deficit*excess))//deficit
    while t <= diagonal:
        numerator, denominator = total*(t+1)-excess,deficit*t-total
        bound = t*numerator//denominator
        if first > bound:
            return
        if bound-first < 8*modulus:
            for p in range(first,bound+1,modulus):
                counts['discriminants'] += 1
                u,rem = divmod(deficit*p+excess,total)
                if rem:
                    continue
                u -= 1
                disc = u*u-4*p
                if disc<0:
                    continue
                sq = isqrt(disc)
                if sq*sq==disc and (u-sq)%2==0 and t<=(u-sq)//2<=diagonal:
                    raise AssertionError((core,excess,(u-sq)//2,(u+sq)//2))
            return
        w,rem = divmod(numerator,denominator)
        assert rem or w<=t, (core,excess,t,w)
        t += 1
        counts['direct'] += 1


def check(delta):
    xhi = M+delta
    yhi = M+2*delta+5
    prime = prime_table(M-4,yhi)
    primes = [M-4+i for i,b in enumerate(prime) if b]
    zlo,zhi = 2*M-9, xhi+yhi+7
    high_prime = prime_table(zlo,zhi)
    counts = Counter()
    for ix,x in enumerate(primes):
        if x>xhi:
            break
        # E=M+x+y+k <3x and k>=-5.
        end = bisect_right(primes,2*x-M+4)
        for y in primes[ix+1:end]:
            xy = x+y
            for k in (-5,-3,-1):
                e = M+xy+k
                if e%36 not in (6,30) or e>=3*x:
                    continue
                counts['pair_excesses'] += 1
                for h in H:
                    z = xy+k-h
                    assert zlo<=z<=zhi
                    if not high_prime[z-zlo]:
                        continue
                    counts['prime_triples'] += 1
                    terminal(M*x*y*z,S*(x+1)*(y+1)*(z+1),e,z+2,counts)
    print('through first-prime offset',delta,counts,flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(int(sys.argv[1]))
