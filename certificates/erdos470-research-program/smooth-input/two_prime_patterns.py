"""Independent finite audit of a target excess with two unrestricted exterior primes."""
from functools import cache
from itertools import combinations
from math import gcd,isqrt,prod
import sys

P=(3,5,7,11,13,17,19,23,29,31)
def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def test(E):
    # At least two new odd primes implies N>E for all tested targets.
    assert 0<E<37*41
    small=[p for p in range(37,E+1) if prime(p)]
    large=[p for p in range(max(37,E+1),max(37,E+1)+100) if prime(p)][:2]
    assert len(large)==2
    exterior=[]
    for k in (0,1,2):
        for known in combinations(small,k):
            primes=known+tuple(large[:2-k])
            exterior.append((prod(known),prod(primes),prod(p-1 for p in primes)))
    @cache
    def represents(n):
        possible={0}
        for v in range(1,E+1):
            if n%v==0:
                possible.update([r+v for r in possible if r+v<=E])
                if E in possible:return True
        return False
    def walk(i,h,s,locked,numerator,denominator):
        if 37*41*numerator<=2*36*40*denominator or s>=2*h or E%gcd(locked,h) or represents(h):
            return False
        if i==len(P):
            return any(numerator*a>2*denominator*b and E%gcd(locked,h*f)==0
                       and not represents(h*f) for f,a,b in exterior)
        p=P[i];power=1;block=1;e=0
        while True:
            # Once all small powers are present, retain one infinite exponent tail.
            if power*p>E and (not E%2 or not e%2):
                return walk(i+1,h*power,s*block,locked,numerator,denominator)
            if not E%2 or not e%2:
                pp=power*p
                if walk(i+1,h*power,s*block,locked*block,numerator*(pp-1),denominator*pp):
                    return True
            power*=p;block=1+p*block;e+=1
    return walk(0,1,1,1,prod(P),prod(p-1 for p in P))

if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:3])
    for target in range(lo,hi+1):
        print(target, int(test(target)),flush=True)
