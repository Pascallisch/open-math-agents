"""Construct distinct physical divisors in sample banks. The all-height proof is analytic."""
from functools import cache

p = 157
digits = {0: ()}
for d in (1,3,5,9,15,25,45,75,225):
    for old, subset in list(digits.items()):
        digits.setdefault(old+d, subset+(d,))
band = sorted(x for x in digits if x <= 178)
assert band[0] == 0 and band[-1] == 178
assert max(b-a for a,b in zip(band,band[1:])) == 2
assert all(x-1 in digits or x+1 in digits for x in band)
paired = [x for x in digits if x+p in digits]
assert len({x%p for x in paired}) == 95 and len({x%p for x in digits}) == 155


@cache
def pure(k, value):
    if k < 0:
        return () if value == 0 else None
    if value < 0 or value > 403*(p**(k+1)-1)//(p-1):
        return None
    for d in range(value % p, 404, p):
        if d in digits:
            tail = pure(k-1, (value-d)//p)
            if tail is not None:
                return digits[d]+tuple(p*c for c in tail)
    return None


class PhysicalBank:
    def __init__(self,r,k):
        self.r,self.k,self.B = r,k,p**k
        self.g = 403*r+560
        self.U = 150*r*self.B
        assert self.B >= 5*r and r >= 7 and r != 157
        self.pairs = {(a+r*b)%p:(a,b) for a in paired for b in digits}
        assert len(self.pairs)==p
    def raw(self,value):
        r,k,B = self.r,self.k,self.B
        assert self.g<=value<=self.U
        z = min(178*(B//p),(value-self.g)//(p*r))
        if pure(k-1,z) is None:
            z-=1
        upper_r = pure(k-1,z)
        assert upper_r is not None
        left=value-p*r*z
        assert self.g<=left<=178*B
        a,b=self.pairs[left%p]
        for digit in (a,a+p):
            rem=left-digit-r*b
            assert rem%p==0
            tail=pure(k-1,rem//p)
            if tail is not None:
                return (digits[digit]+tuple(r*c for c in digits[b])+
                        tuple(p*c for c in tail)+tuple(p*r*c for c in upper_r))
        raise AssertionError('paired low digit')

    def tower(self,h,value):
        r=self.r
        if h==1:
            return self.raw(value)
        shift=r**h
        z=min(178*self.B,(value-self.g)//shift)
        if pure(self.k,z) is None:
            z-=1
        part=pure(self.k,z)
        assert part is not None and 0<=z<=178*self.B
        left=value-z*shift
        assert self.g<=left<=150*self.B*r**(h-1)
        return self.tower(h-1,left)+tuple(shift*c for c in part)


for r in (7,167,181,1009,4909,65537):
    k=2
    while p**k<5*r:
        k+=2
    bank=PhysicalBank(r,k)
    for h in (1,2,3,4):
        for w in (bank.g,bank.g+1,2*bank.g+17,17*bank.B*r**h,
                  150*bank.B*r**h-1,150*bank.B*r**h):
            coins=bank.tower(h,w)
            assert len(coins)==len(set(coins)) and sum(coins)==w
            assert all((225*bank.B*r**h)%coin==0 for coin in coins)
    print('literal controls',r,k,24)
