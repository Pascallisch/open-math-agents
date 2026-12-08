# cross-check solvers vs brute force on toy kernels A (odd, deficient), p<=P, r via exact quotient
import json
from gmpy2 import mpz,is_prime
from sympy import divisor_sigma, primerange
from p28 import solve_P, solve_R, sig
brute=set(); viaP=set(); viaR=set(); n=0
for A in range(3,3001,2):
    s=mpz(int(divisor_sigma(A))); A=mpz(A); D=2*A-s
    if D<=0: continue
    for p in primerange(3,400):
        if A%p==0: continue
        p=mpz(p)
        for a in range(2,9):
            E=2*A*p**a-s*sig(p,a)
            if E>0 and (2*A*p**a+6)%E==0:
                r=(2*A*p**a+6)//E-1
                if r>1 and is_prime(r) and A%r and r!=p: brute.add((int(A),int(p),a,int(r)))
        if D*p>2*A:
            for h in solve_P(A,s,D,p)[0]:
                if h['r']>1 and h['r_prime'] and h['distinct'] and A%h['r']: viaP.add((int(A),h['p'],h['a'],h['r']))
    for r in primerange(3,20000):
        r=mpz(r)
        if A%r==0 or D*r<=s: continue
        for h in solve_R(A,s,D,r)[0]:
            if h['p_prime'] and h['distinct'] and A%h['p'] and h['p']<400 and h['a']<=8: viaR.add((int(A),h['p'],h['a'],h['r']))
bP={t for t in brute}
print('brute',len(brute),sorted(brute)[:12])
# every brute hit must be found by solve_P (if Dp>2A) or by solve_R (if r<20000)
missP=[t for t in brute if t not in viaP and t[3]>=20000]
missR=[t for t in brute if t[3]<20000 and t not in viaR]
print('missed by P (r>=2e4):',missP,' missed by R:',missR)
print('P extra',sorted(viaP-brute)[:5],' R extra (p<400,a<=8)',sorted(viaR-brute)[:5])
