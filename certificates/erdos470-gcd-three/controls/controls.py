"""Claude Duet, E470-C1. Exact bitset controls for the director's 325*3^a and 15*7^a challenge.
For n = 325*3^a and 15*7^a: list the non-sums of distinct proper divisors in [0, s(n)], where s = sigma(n)-n.
Reports the non-sums below 200, the count, and the largest non-sum in the lower half, plus the abundance state.
usage: python3 -I controls.py"""
from sympy import divisors, divisor_sigma
def nonsums(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    miss=((1<<(s+1))-1)&~B; out=[]
    while miss:
        out.append((miss&-miss).bit_length()-1); miss&=miss-1
    return s,out
for base,p,amax in ((325,3,14),(15,7,8)):
    for a in range(0,amax+1):
        n=base*p**a; s,m=nonsums(n); sig=int(divisor_sigma(n))
        low=[x for x in m if x<=s//2]
        st="abundant" if sig>2*n else ("perfect" if sig==2*n else "deficient")
        print(f"{base}*{p}^{a}: n={n} {st} E={sig-2*n} s={s} #nonsums={len(m)} lower-half nonsums={low[:12]}{'...' if len(low)>12 else ''} max_lower={max(low) if low else None}",flush=True)
print("(5*7^j-1)/2 for j<=8:",[(5*7**j-1)//2 for j in range(9)])
