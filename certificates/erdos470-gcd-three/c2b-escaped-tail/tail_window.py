# Several escaped singleton primes on X: hole structure of P(X q1 ... qt) (window F, hole count).
import sys, itertools
from sympy import divisors, primerange, divisor_sigma
def holes(n):
    D=divisors(n)[:-1]; s=sum(D); B=1
    for t in D: B|=B<<t
    miss=((1<<(s+1))-1)&~B; H=[]; x=miss
    while x and len(H)<100000: lb=x&-x; H.append(lb.bit_length()-1); x^=lb
    return s,H
X=int(sys.argv[1]); qs=[int(a) for a in sys.argv[2].split(',')]
sX=int(divisor_sigma(X))-X
for t in range(1,len(qs)+1):
    n=X
    for q in qs[:t]: n*=q
    s,H=holes(n); low=[h for h in H if h<=s//2]
    # largest hole in lower half, and largest hole below the first prime
    print(t,qs[:t],'s',s,'holes',len(H),'F',max(low) if low else None,'low<q1',[h for h in low if h<qs[0]][-6:],'top lows',low[-6:],flush=True)
