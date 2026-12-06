from itertools import combinations
from math import isqrt


def divisors(n):
    return sorted({d for k in range(1, isqrt(n)+1) if n % k == 0 for d in (k,n//k)})


def subsets(coins):
    return {sum(row) for k in range(len(coins)+1) for row in combinations(coins,k)}


small = [H for H in range(1,794,2) if sum(divisors(H)) == 2*H-4]
assert small == [5]
G = 552
A = 2*G+2
assert 4*A*A+G+4 == 4893500 < 868538925
coins = divisors(225)
assert coins == [1,3,5,9,15,25,45,75,225]
U = subsets(coins)
assert len(U) == 326 and max(U) == 403


def residual_options(T, delta, available):
    a,b = (T+delta)//2,(T-delta)//2
    assert a % 2 == b % 2 == 0
    m = 2*(T-3)
    # Enumerate the two independently chosen coefficients, then infer the
    # optional H coin from their sum rather than iterating the coin first.
    house = [z for z in range(m+1) if available(z)]
    for x in house:
        for y in house:
            eps = m-x-y
            if eps in (0,1):
                yield eps,x,y,4*(T-1-a*b)+a*x+b*y


small_sums = 0
narrow = 0
for T in range(4,279,2):
    m=2*(T-3)
    assert m < G and any(2*x >= m and m-x in U for x in U)
    small_sums += 1
    for delta in range(2,24,2):
        if (delta-T) % 4:
            continue
        allowed=lambda n:n in U or n>=G
        assert any(allowed(z) for _,_,_,z in residual_options(T,delta,allowed)), (T,delta)
        narrow += 1
assert small_sums == 138 and narrow == 759
extreme = {z for _,_,_,z in residual_options(6,22,lambda n:n in U or n>=G+1) if z>=0}
assert extreme and max(extreme) == 552 and not extreme.intersection(U)

print("Odd deficiency-four cores below 794:",small)
print(len(coins),"small divisors,",len(U),"subset sums,",small_sums,"leading coefficients,",narrow,"narrow gap cases")
print("552 endpoint replayed; selected seed at 553 and (T,delta)=(6,22) has residuals",sorted(extreme))

for n, terms in ((945, (3,27)), (2205, (1,5,9,21))):
    assert len(terms)==len(set(terms)) and all(n % d==0 and d<n for d in terms)
    assert sum(divisors(n))-2*n==sum(terms)>0
assert sum(divisors(315))<630

def squared(r):
    return 4*r*r+4*r-2, 4*r*r-2*r-2, 4*r*r-4*r-2, 4*r*r+2*r-2

assert squared(3)==(46,28,22,40)
assert {1,21,46,28} <= U and 40+2*3==46
assert set(squared(9)) <= U and min(squared(15)) > 552

H = 868538925  # Exact polynomial controls, no assertion that sigma(H)=2H-4.
for r in range(3,A,2):
    p,q=H-1-r,H-1+r
    m,z,n,w=squared(r)
    s=2*H-4
    assert s*(1+p+p*p)*(1+q)-2*H*p*p*q == m*p+z
    assert s*(1+p)*(1+q+q*q)-2*H*p*q*q == n*q+w
    assert 6<=min(m,z,n,w) and max(m,z,n,w)<4*A*A
print("All-height H=5 controls and repeated-row polynomial checks passed")
