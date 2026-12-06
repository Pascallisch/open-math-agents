"""Independent literal row and inverse-core checks."""
from itertools import combinations
from fractions import Fraction as F
from math import gcd, isqrt

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

N,H,U=15015,105,143
assert H*U==N and gcd(H,U)==1
for p in (3,5,7,11,13):
    M=N//p
    assert sum(divs(M))<2*M
S=sum(divs(H)); delta=2*H-S; E=sum(divs(N))-2*N
D=divs(H)
rows={v:{(U//v)*d for d in D} for v in divs(U) if v>1}
full=set().union(*rows.values())
assert sum(map(len,rows.values()))==len(full)
assert sum(full)==delta*U+E
picked={13*d for d in (1,5,15,21,35)}|{11*d for d in (105,35,3)}
assert picked<=full and sum(picked)==delta*U
omitted=full-picked
assert sum(omitted)==E and all(N%d==0 and d<N for d in omitted)
assert F(sum(picked&rows[11]),U)==7 and F(sum(picked&rows[13]),U)==11
assert rows[143]<=omitted and sum(rows[143])==192
for h in (3,105):
    u=N//h
    all_lower={d for d in divs(N) if d%u!=0 or d not in {u*e for e in divs(h)}}
    assert all_lower=={d*e for d in divs(u) if d<u for e in divs(h)}

# Check constant and positivity conditions for the prime-power-core obstruction.
I=lambda p:F(p*p+p+1,p*p)
assert F(11,10)*I(3)*I(5)==F(4433,2250)<2
assert F(5,4)*I(7)*I(11)<2
assert F(7,6)*I(5)*I(11)<2 and F(7,6)*I(3)*I(11)<2
assert {1+x+x*x for x in [0,1,2]}=={1,3,7}
for b in range(1,10):
    assert 6*(sum(divs(7**b))*403-450*7**b)==121*7**b-403
    assert sum(divs(5**b))%3 in (0,1)
# Manual formal reconstruction rather than factoring the resultant through its full divisor list.
d,m,L=246,458,11188
l=2*d+m
C=(m*m+d*m+d*d)**2+2*d*l*l
assert C%L==0
s=(L-d+m)//l
S=((d*s-m)**2+2*d)//L
A=(S+d)//2
t=(d*s-m+S*(s-1))//d
p,q=(s-isqrt(s*s-4*t))//2,(s+isqrt(s*s-4*t))//2
assert (A,p,q,S)==(401,5,7,556) and sum(divs(A))==402
assert S*int(I(p)*p*p)*int(I(q)*q*q)-2*A*t*t==2
assert sum(divs(A))*int(I(p)*p*p)*int(I(q)*q*q)-2*A*t*t==-272116
print('Actual N=15015, dual mass=2574, excess=2226, mandatory missed cross mass=192')
print('Prime-power core bounds and formal inverse checked; actual E = -272116')
