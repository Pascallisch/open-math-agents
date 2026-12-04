"""Spot-check of the sharp coverage cited in Theorem F (Yu's block criterion):
for deficient c = 1155*p1*...*pm built with increasing primes, each p_j <= s(c_{j-1})-5
or p_j = s(c_{j-1})-2, the sums of distinct proper divisors of c are exactly
[0, s(c)] minus {2, s(c)-2}.  Also prints negative controls just past the cutoff.
usage: python3 -I check_yu_chains.py"""
import random
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def gaps(ds,c,sig):
    s=sig-c; m=1
    for d in ds:
        if d!=c: m|=m<<d
    m&=(1<<(s+1))-1
    inv=~m & ((1<<(s+1))-1)
    out=[]; 
    while inv and len(out)<12:
        b=(inv&-inv).bit_length()-1; out.append(b); inv&=inv-1
    return s,out
def extend(ds,c,sig,p): return ds+[d*p for d in ds], c*p, sig*(p+1)
random.seed(470)
base=([1,3,5,7,11,15,21,33,35,55,77,105,165,231,385,1155],1155,2304)
tested=ok=0
# one appended prime: every prime 13..s-5 and s-2 that keeps c deficient
ds,c,sig=base; s=sig-c
for p in range(13,s-1):
    if not isprime(p) or not (p<=s-5 or p==s-2): continue
    D2,c2,g2=extend(ds,c,sig,p)
    if g2>=2*c2: continue
    s2,miss=gaps(D2,c2,g2); tested+=1; ok+= miss==[2,s2-2]
    if miss!=[2,s2-2]: print("MISMATCH one",p,miss)
print(f"one appended prime: {tested} deficient cases, exact coverage in {ok}")
# two appended primes, second prime at or near its cutoff, c below 4e8
t2=o2=0
for p in [q for q in range(13,1145) if isprime(q)]:
    D2,c2,g2=extend(*base,p)
    if g2>=2*c2: continue
    s2=g2-c2
    for q in sorted({x for x in [s2-2,s2-5,s2-7,s2-11]+[random.randrange(p+2,s2-4) for _ in range(3)] if x>p and isprime(x)}):
        if c2*q>4*10**8: continue
        D3,c3,g3=extend(D2,c2,g2,q)
        if g3>=2*c3: continue
        s3,miss=gaps(D3,c3,g3); t2+=1; o2+= miss==[2,s3-2]
        if miss!=[2,s3-2]: print("MISMATCH two",p,q,miss)
print(f"two appended primes: {t2} deficient cases, exact coverage in {o2}")
# negative controls: primes just above the cutoff (s-4, s-3, s-1 or beyond) for one prime
for p in range(13,1300):
    if isprime(p) and p in (s-4,s-3,s-1) or (isprime(p) and s<p<s+40):
        D2,c2,g2=extend(*base,p)
        s2,miss=gaps(D2,c2,g2)
        print(f"control p={p} (s(1155)={s}): deficient={g2<2*c2}, first missing sums {miss[:6]}")
