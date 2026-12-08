"""Exact endpoint and height bounds for the H_b mixed two-base construction."""
from fractions import Fraction
from math import prod

fixed = ((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),
         (1051,1),(1087,1),(1951,1),(68311,1),(173592403,1))
x = 88494327859513
V = prod(p**e for p,e in fixed)
S = prod(sum(p**j for j in range(e+1)) for p,e in fixed)

def crossing(b):
    h = V*x**b
    d = 2*h-S*sum(x**j for j in range(b+1))
    return Fraction(2*h,d)

T1,T2 = crossing(1),crossing(2)
D = 2*V*(x-1)-S*x
assert D>0 and D*x+S > 6*(x-1)
Tinf = Fraction(2*V*(x-1),D)
assert 10**17<T1<T2<Tinf and int(T2)==int(Tinf)
assert int(T1)%25==0 and int(T2)%2==0
L = 1+int(Tinf)
U = 1+max(int(T+T*T/(1+int(T)-T)) for T in (T1,Tinf))
assert 2*L+1 < U and S>6*max(U,x)
M = 2*S*S*x*(U+1)**2*(2*L+1)
assert M < x**14 and M < (10**17)**12
assert x**13 < M and (10**17)**11 < M
# Planted physical control for the exact mixed quotient, with an unrelated small core.
assert (8*13+6, 2*7*3**2-8*13)==(110,22)
print('L =', L, 'U =', U)
print('M =', M)
print('all mixed solutions have 1 <= b <= 13 and 2 <= a <= 11')

# Modulo 9, σ(P)/3=1 mod 3. A terminal singleton r must be 1 modulo 3.
pairs = set()
for b in range(1,14):
    if (b+1)%3 == 0 or (b+1)%4 == 0:
        continue
    assert V % 9 == 0 and S % 9 == 6 and x % 3 == 1
    for a in range(2,12):
        for u in (1,2):
            if ((b+1)*sum(pow(u,j,3) for j in range(a+1))) % 3 == 1:
                pairs.add((b,a))
assert len(pairs) == 33
print('Exponent pairs surviving the modulo-9 condition:',len(pairs))
Ks = []
for b,a in sorted(pairs):
    h = V*x**b
    t = S*sum(x**i for i in range(b+1))//2
    A, B = 3*(h-t), h*(t+3)
    K = h*B**a + 3*A**a
    Ks.append(K)
    h0, s0 = h//3, t//3
    assert 3*h0 == h and 3*s0 == t and t%2==0
    smaller = h0*(h0*(s0+1))**a + (h0-s0)**a
    assert K == 3*9**a*smaller
    for p in (3, 17, 100088415978312737):
        Z = sum(p**i for i in range(a+1))
        f,g = t*Z+3, h*p**a-t*Z
        assert h*(p-1)*f-t*p*(f+g) == A*p-B
        assert (A**a*(f+g)-K - h*((A*p)**a-B**a)) == 0
# H=7, p=3, a=2 gives f/g=5 and g|K.
assert (7*(7*7)**2+3*(3*3)**2)%11==0
def digits(n):
    lo, hi = 0, n.bit_length()
    while hi-lo>1:
        m = (lo+hi)//2
        if 10**m<=n:
            lo=m
        else:
            hi=m
    return lo+1

print('Unreduced K digit range', digits(min(Ks)), digits(max(Ks)))
