from fractions import Fraction as F
from math import gcd,isqrt

def divisors(n):
    ds=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            ds.append(d)
            if d*d!=n:ds.append(n//d)
    return sorted(ds)

def product_balanced(values):
    terms=list(values)
    if not terms:return 1
    while len(terms)>1:
        terms=[terms[i]*terms[i+1] if i+1<len(terms) else terms[i]
               for i in range(0,len(terms),2)]
    return terms[0]

Y=906465
S=sum(divisors(Y));s=S-Y
assert (S,s,2*Y-S,gcd(S,2*Y))==(1693440,786975,119490,210)
bits=1
for d in divisors(Y)[:-1]:bits|=bits<<d
holes=((1<<(s+1))-1)^bits
assert (holes & holes>>1)==0
hs=[]
while holes:
    m=holes&-holes
    hs.append(m.bit_length()-1)
    holes-=m
assert hs==[2,14,17,70,73,85,88,91]+[s-x for x in [91,88,85,73,70,17,14,2]]
F0=92; Q0=(s-2*F0+1)//2
assert Q0==393396
# Duet's conservative exact product-count bound after at least one old base.
x=F(210,S*12)
z=F(s*12-185,2)*(x-x*x/2)
assert z>48
# Both multiplicative factors, rewritten in 1/t, increase with t>=12.
assert 1-F(185,s*12)>0 and 1-F(105,S*12)>0
# Duet initial rank lower via second order alternating log.
x=F(2*Y-S,S)
assert 26778<Q0*(x-x*x/2)<26779
# New later restart: integer deficiency D_d>=210 and D_d<d/2,
# and x*(d-183-x) increases throughout 210<=x<=D_d.
assert 2*F(2*Y-S,Y)+F(183,Y)<1
assert F(210,4)*(1-F(393,Y))>52
# Exact optimizer at the initial jump, using the smallest eligible primes.
N=1_000_000
flags=bytearray(b'\1')*(N+1)
flags[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if flags[p]:
        flags[p*p::p]=b'\0'*((N-p*p)//p+1)
P=[p for p in range(Q0+1,N+1) if flags[p]]
assert len(P)>=43533
q=P[:43532]
A=product_balanced(q);B=product_balanced(p-1 for p in q)
assert q[0]==393401 and q[-1]==977257 and P[43532]==977269
assert S*A<=2*Y*B and S*A*P[43532]>2*Y*B*(P[43532]-1)
print('Duet core numbers, exact holes, and independent 49/26779 bounds checked')
print('refreshed deficient stages: later jump needs at least 53 fresh bases')
print('initial jump exact saturation threshold: 43533 fresh bases',q[0],P[43532])

# Independent observed stage center at B=17, matching a compliant actual prime stage.
N=Y*17
proper=divisors(N)[:-1]
z=1
for d in proper:z|=z<<d
u=sum(proper)
want=((1<<(u-2*F0+1))-1)<<F0
assert (z&want)==want
h=((1<<(u+1))-1)^z
assert not h & (h>>1)
print('actual prime stage 17: full old-plus-new proper center and gap ≤2')
