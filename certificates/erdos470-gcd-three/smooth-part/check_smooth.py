"""Claude Duet, E470-C1 checks for the smooth-part criterion and the 1155 corollaries.
usage: python3 -I check_smooth.py   (standard library only)"""
from math import gcd, isqrt
from fractions import Fraction
import random

def divisors(n):
    ds=[]
    for i in range(1,isqrt(n)+1):
        if n%i==0: ds+=[i] if i*i==n else [i,n//i]
    return sorted(ds)
def sumset(ds,cap):
    m=1
    for d in ds: m|=m<<d
    return m & ((1<<(cap+1))-1)
def factor(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def sigma(n):
    s=1
    for p,a in factor(n).items(): s*=(p**(a+1)-1)//(p-1)
    return s

# 1. Smooth-part criterion against brute force, all abundant n <= 30000 (includes the even weird numbers)
weird_bf=[]; mism=0; tested=0
for n in range(2,30001):
    E=sigma(n)-2*n
    if E<=0 or E>=n: continue
    tested+=1
    bf=(sumset(divisors(n)[:-1],E)>>E)&1
    cE=1
    for p,a in factor(n).items():
        if p<=E: cE*=p**a
    crit=(sumset(divisors(cE),E)>>E)&1
    if bf!=crit: mism+=1
    if not bf: weird_bf.append(n)
print(f"[1] abundant n<=30000 with 0<E<n: {tested}, criterion mismatches {mism}, weird found {len(weird_bf)}: first {weird_bf[:8]}")

# 2. Sums of all divisors of 1155
D=sumset(divisors(1155),2304)
miss=[x for x in range(2305) if not (D>>x)&1]
print("[2] sums of divisors of 1155 miss", miss, "; multiples of 6 missing:", [x for x in miss if x%6==0])

# 3. E = 6 (mod 12) for odd Q coprime to 1155 (random sample; proof in the note)
bad=0
for _ in range(20000):
    Q=random.randrange(1,10**7)*2+1
    if gcd(Q,1155)!=1: continue
    E=sigma(1155*Q)-2*1155*Q
    if E%12!=6: bad+=1
print("[3] random odd Q coprime to 1155: E mod 12 != 6 in", bad, "cases")

# 4. Small-excess regime: number of distinct primes > 2310 needed for abundance of 1155*Q
def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
prod=Fraction(1);k=0;p=2311
while prod<=Fraction(385,384):
    if isprime(p): prod*=Fraction(p,p-1); k+=1; last=p
    p+=2
print(f"[4] primes all > 2310 need at least {k} distinct primes (k-th smallest is {last})")

# 5. Codex's priority instance: c_E = 1155*577
c=1155*577; s=sigma(c)-c; d=2*c-sigma(c)
print(f"[5] c=666435: s(c)={s}, deficiency {d}, window ({s},{c}) contains 665286: {s<665286<c}")

# 6. Example with E <= 2304 and three outside primes
for N in [1155*467*2269*47353]:
    E=sigma(N)-2*N
    # explicit subset by search
    from itertools import combinations
    ds=divisors(1155)
    sol=next(c for k in range(1,17) for c in combinations(ds,k) if sum(c)==E)
    print(f"[6] N=1155*467*2269*47353={N}: E={E}, 0<E<=2304: {0<E<=2304}, E = {'+'.join(map(str,sol))}")
