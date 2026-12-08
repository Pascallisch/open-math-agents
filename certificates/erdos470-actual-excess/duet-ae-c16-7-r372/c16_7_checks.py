# AE-C16.7 replays.
# (1) Controls: every odd Q <= 2e8 with 0 < c = 104 sigma(Q) - 105 Q <= 2000 (file ctrl_2e8_c2000.txt, from ctrl_sieve.c).
#     For each block p^f || Q, A = Q/p^f, g = 105A - 104 sigma(A), u = sigma(p^(f-1)):
#       identity u (105A - p g) = g + c;  gcd(Q, sigma(Q)) | c;
#       if g >= 1 and p g > c:  f >= 2  <=>  p = floor((105A-1)/g);  f = 1  <=>  (p+1) g = 105A - c.
# (2) Local barrier witness: for m = 2^10 3^3 5^2 7^2 13^2 157 and B = 317^4, the prime l in the class
#     l = (104 sigma(B) - 157) / (105 B - 104 sigma(B)) mod m, l > 942, gives Q = B l with 104 sigma(Q) = 105 Q + 157 mod m.
import sys, math, gmpy2
from sympy import factorint, isprime
def sg(f):
    s=1
    for r,e in f.items(): s*=(r**(e+1)-1)//(r-1)
    return s
L=[tuple(map(int,l.split())) for l in open('ctrl_2e8_c2000.txt')]
nb=nrig=ngcd=0; gpos=0
for Q,c in L:
    f=factorint(Q); sQ=sg(f); assert 104*sQ-105*Q==c
    G=math.gcd(Q,sQ); assert c%G==0; ngcd+=1
    for p,e in f.items():
        A=Q//p**e; sA=sg({r:x for r,x in f.items() if r!=p}); g=105*A-104*sA; u=(p**e-1)//(p-1)
        assert u*(105*A-p*g)==g+c
        nb+=1
        if g>=1: gpos+=1
        if g>=1 and p*g>c:
            nrig+=1
            assert (e>=2)==(p==(105*A-1)//g)
            assert (e==1)==((p+1)*g==105*A-c)
print(f'controls: {len(L)} solutions of 104 sigma(Q)-105Q=c, 0<c<=2000, odd Q<=2e8; {nb} blocks; g>=1 on {gpos}; rigidity tested on {nrig} blocks with pg>c; gcd(Q,sigma Q)|c on all {ngcd}: all identities hold')
m=2**10*3**3*5**2*7**2*13**2*157
B=317**4; sB=sg({317:4}); cB=104*sB-105*B; num=157-104*sB
assert math.gcd(cB,m)==1 and math.gcd(num,m)==1
l0=(num*pow(cB,-1,m))%m; l=l0
while not (l>942 and isprime(l)): l+=m
Q=B*l; sQ=sB*(l+1)
print(f'local barrier witness: m={m}, B=317^4, l={l} (prime), Q=317^4*l: (104 sigma(Q) - 105 Q - 157) mod m = {(104*sQ-105*Q-157)%m}; exact value 104 sigma(Q)-105Q = {104*sQ-105*Q}')
