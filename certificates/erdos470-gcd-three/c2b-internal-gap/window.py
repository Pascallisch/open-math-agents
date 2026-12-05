# Window property W(F): P(N)=[0,s] minus (L u (s-L)), L in [0,F]. Test on c=105 chains with an escape.
import sys
from sympy import divisors, primerange, divisor_sigma
def holes(n):
    D=divisors(n)[:-1]; s=sum(D); B=1
    for t in D: B|=B<<t
    miss=((1<<(s+1))-1)&~B; H=[]; x=miss
    while x: lb=x&-x; H.append(lb.bit_length()-1); x^=lb
    return s,H
def show(n,tag):
    s,H=holes(n); low=[h for h in H if h<=s//2]; sym=all((s-h) in set(H) for h in H)
    print(tag,n,'s',s,'holes',len(H),'F',max(low) if low else None,'sym',sym,'low',low if len(low)<25 else len(low),flush=True)
    return s,low
c=105; show(c,'core')
for q in (89,97):
    s1,_=show(c*q,'escape')
    for r in [x for x in primerange(q+1,q+40)][:3]:
        s2,low2=show(c*q*r,' recover r=%d'%r)
        F=max(low2)
        for p in [x for x in primerange(r+1,700)][::6][:6]:
            if 2*c*q*r*p<=int(divisor_sigma(c*q*r*p)): continue
            show(c*q*r*p,'   next p=%d (s-2F=%d)'%(p,s2-2*F))
