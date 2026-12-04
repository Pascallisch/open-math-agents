"""Find the first remaining prime-power height case in the deficiency-one branch."""
from math import isqrt

height = 10**28
def prime(p):
    return p > 2 and p % 2 and all(p % j for j in range(3,isqrt(p)+1,2))

def upper_numerator(p,a,k):
    q = p**a
    return q*((p*q-1)//(p-1)-p*k)

admissible = []
for a in range(2,17):
    # At c=1, H is square and M=p^a H, so k is odd at even a.
    k = 2 if a%2 else 3
    if a == 2:
        # k=3 would give 2H=(p-1)^2 with positive square H.
        k = 5
    lo,hi = 6,7
    while upper_numerator(hi,a,k) < 2*height:
        hi *= 2
    while hi-lo>1:
        mid=(hi+lo)//2
        if upper_numerator(mid,a,k) >= 2*height:
            hi=mid
        else:
            lo=mid
    p=hi
    while p%8 not in (1,7) or not prime(p):
        p+=1
    lower=p**a+k
    admissible.append((lower,p,a,k))
    print(a,p,k,lower)
e,p,a,k=min(admissible)
assert 7**17>e and 3*e**2<8*height and e<3*10**14
assert e>isqrt(2*height)
print('first height-compatible tuple e,p,a,k', e,p,a,k)
print('every odd weird input through absolute excess', e-1, 'is primitive')
