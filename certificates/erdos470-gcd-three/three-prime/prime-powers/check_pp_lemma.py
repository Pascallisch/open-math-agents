"""Claude Duet, E470-C1. Exact bitset test of Lemma PP: for c = 1155 and primes p <= 1144 (Yu spacing),
the proper-divisor sums of c*p^a are exactly [0, s] minus {2, s-2}, s = sigma(c p^a) - c p^a.
Big-int bitsets; one shift-or per divisor.  usage: python3 -I check_pp_lemma.py"""
from sympy import primerange, divisors
def holes(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    full=(1<<(s+1))-1; miss=full&~B
    out=[]; 
    while miss and len(out)<6:
        lo=(miss&-miss).bit_length()-1; out.append(lo); miss&=miss-1
    return s,out
bad=0; n=0
for a,P in ((2,list(primerange(13,240))),(3,list(primerange(13,48)))):
    for p in P:
        s,h=holes(1155*p**a); n+=1
        if h!=[2,s-2]: bad+=1; print("EXCEPTION a=%d p=%d holes"%(a,p),h[:6],"s=",s)
print("cases",n,"exceptions",bad)
