from math import gcd, isqrt, prod

def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))

blocks = [631, 967, 997, 1051, 1237, 100003]
H = 317**4*prod(blocks)
A = 104*sum(317**i for i in range(5))*prod(t+1 for t in blocks)
B = 105*H
d = B-A
def F(p): return d*p*p-A*p-A
def numerator(p, c=157): return A*(p*p+p+1)-c
def cross(p): return numerator(p)-p*F(p)
assert F(979) < 0 < F(980)
assert cross(1958) > 0 > cross(1959)
assert 978*d < A < 979*d
count_p = count_p_integral = count_r = count_r_square = 0
hits = []
for p in range(980,1959):
    if not prime(p) or p % 3 != 2 or H % p == 0: continue
    count_p += 1
    q, rem = divmod(numerator(p), F(p))
    if rem: continue
    count_p_integral += 1
    if q > p and prime(q) and H % q and gcd(q+1,105*157)==1:
        hits.append((p,q))
for r in range(979,1959):
    if not prime(r) or r%3 != 1 or H%r == 0 or gcd(r+1,105*157) != 1: continue
    count_r += 1
    a = r*d-A
    b = A*(r+1)
    c = 157-b
    assert a > 0 and c < 0
    D = b*b-4*a*c
    z = isqrt(D)
    if z*z != D or (b+z)%(2*a): continue
    count_r_square += 1
    p=(b+z)//(2*a)
    if p > r and prime(p) and p%3==2 and H%p and F(p)>0 and F(p)*r==numerator(p):
        hits.append((p,r))
print('p-first tested, integral quotients:',count_p,count_p_integral)
print('r-first tested, integral quadratic roots:',count_r,count_r_square)
print('hits:',hits)
assert not hits

for p,r in [(1013,1033),(1019,1009)]:
    assert prime(p) and prime(r) and p%3==2 and r%3==1 and H%p and H%r
    shift=A*(p*p+p+1)*(r+1)-B*p*p*r
    assert shift>0 and F(p)*r==numerator(p,shift)
    aa=r*d-A; bb=A*(r+1); cc=shift-bb
    D=bb*bb-4*aa*cc
    assert D==(2*aa*p-bb)**2
    print('planted:',p,r,'shift',shift,'order',('p<r' if p<r else 'r<p'))
