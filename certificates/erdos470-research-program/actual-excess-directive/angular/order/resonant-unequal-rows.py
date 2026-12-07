"""Verify divisor subset certificates and polynomial coefficients for five families."""
from itertools import product

# Every triple (a,b,c) represents the normalized digit a*A + b*h + c.
# Rows are 1, p, p^2, p^3, q, pq.  A = 3p-4 and h = (3p-1)/2.
def plain(k):
    return (0, 0, k)

def complement(k):
    return (1, 0, -k)

def general(u, v):
    return [complement(224-8*u), complement(296-4*u-8*v),
            plain(4*v-3*u-4), plain(72-3*v), plain(u), plain(v)]

rows = {
    175: [complement(188), complement(218), (0,1,13), plain(48), (0,1,5), plain(6)],
    245: [plain(96), complement(55), (1,-1,-84), plain(42), (0,1,41), plain(8)],
    385: general(5,18), 455: general(1,12), 715: general(0,1),
}
weights = [(1,), (0,1), (0,0,1), (0,0,0,1), (-8,-4,3), (0,-8,-4,3)]
for H, digits in rows.items():
    divisors=[d for d in range(1,H+1) if H%d==0]
    witness={0:()}
    for d in divisors:
        for z,ds in list(witness.items()):
            witness.setdefault(z+d,ds+(d,))
    coeff=[0]*5
    details=[]
    for (a,b,c),scale in zip(digits,weights):
        coins=witness[abs(c)]
        assert sum(coins)==abs(c) and len(coins)==len(set(coins))
        assert all(H%d==0 for d in coins)
        # Each nonconstant selector is exactly a sum, or the full-row complement.
        assert (a==0 and b in (0,1) and c>=0) or (a==1 and b in (0,-1) and c<=0)
        if b: assert max(coins,default=0)<H  # separate even at h=H
        dpoly=[-8*a-b+2*c,6*a+3*b]
        for (i,s),(j,t) in product(enumerate(scale),enumerate(dpoly)):
            coeff[i+j]+=s*t
        details.append('+'.join(map(str,coins)) or '0')
    assert coeff==[-456,-594,-2,144,0]
    print(H, 'small selections:', ', '.join(details), '; coefficients verified')
