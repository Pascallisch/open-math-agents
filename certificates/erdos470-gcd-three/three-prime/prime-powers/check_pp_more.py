"""Claude Duet, E470-C1. More exact bitset tests of the prime-power statement G(c p^a):
proper-divisor sums of n are [0, s(n)] minus {2, s(n)-2}.  Families:
 (A) 1155 p^a, a=2 for primes p<=700, a=3 for p<=150, a=4 for p<=50, a=5 for p<=23
 (B) two-prime bases with a prime power: 1155*q*p^a and 1155*q^a*p
usage: python3 -I check_pp_more.py"""
from sympy import primerange, divisors, divisor_sigma
import time
def holes(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    miss=((1<<(s+1))-1)&~B; out=[]
    while miss and len(out)<6:
        out.append((miss&-miss).bit_length()-1); miss&=miss-1
    return s,out
def run(label,ns):
    bad=0
    for n in ns:
        s,h=holes(n)
        if h!=[2,s-2]: bad+=1; print("EXCEPTION",label,n,h,"s=",s,flush=True)
    print(label,"cases",len(ns),"exceptions",bad,flush=True)
t=time.time()
run("A a=2",[1155*p**2 for p in primerange(13,700)])
run("A a=3",[1155*p**3 for p in primerange(13,150)])
run("A a=4",[1155*p**4 for p in primerange(13,50)])
run("A a=5",[1155*p**5 for p in primerange(13,24)])
# (B) deficient one-prime base q in [389,1144], then appended p with Yu spacing; keep sigma below ~2e9
B=[]
for q in (389,397,401,409,419,433,449,467,491,521,557,601,661,733,821,953,1129):
    for p in primerange(13,80):
        if p==q: continue
        for n in (1155*q*p**2,1155*q**2*p,1155*q*p**3):
            if divisor_sigma(n)<2_500_000_000: B.append(n)
run("B two-prime bases",B)
print("seconds",round(time.time()-t))
