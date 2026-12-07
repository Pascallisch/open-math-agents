from array import array
from math import isqrt
from functools import cache
B=300_000
S=array('I',[0])*(B+1)
for p in range(1,B+1,2):
    for j in range(p,B+1,2*p):
        S[j]+=p
@cache
def prime(q):
    return q>2 and q%2 and all(q%p for p in range(3,isqrt(q)+1,2))
def divs(A):
    ds=set()
    for k in range(1,isqrt(A)+1,2):
        if A%k==0:ds|={k,A//k}
    return sorted(ds-{A})
hits=0; resonances=0; center_middle=[]; repeated_examples=[]
for A in range(3,B+1,2):
    d=2*A-S[A]
    if d<=0 or d*d>A or d==1:continue
    q,L=divmod(2*A,d)
    if L==0 or L>=d or A%q==0 or not prime(q):continue
    delta=d-L
    E=S[A]-q*delta
    s=S[A]-A
    g=min(s//2,E,q-d if d%2==0 else q//2-d)
    if g<1 or not E>0:continue
    if d==2*delta:resonances+=1
    ds=divs(A);p=1
    for j in ds:p|=p<<j
    if ((p>>g)&((1<<(s-2*g+1))-1))!=((1<<(s-2*g+1))-1):continue
    hits+=1
    if len(repeated_examples)<6:repeated_examples.append((A,q,d,E,g))
    mid=s-g<q*delta<A+g
    if mid:
        h=L//2
        assert h and A%h==0 and ((p>>(E-q*h))&1)
        center_middle.append((A,q,d,g,delta,E,h,(p>>E)&1,((p>>(E-A))&1) if E>=A else 0))
print('limit',B,'cases satisfying the center',hits,'resonant widths before center check',resonances)
print('middle cases',center_middle[:15])

print('Repeated-height positive controls',repeated_examples)
found=[]
@cache
def bitsets(A):
    b=1
    for r in divs(A):b|=b<<r
    s=S[A]-A
    g=(~b&((1<<(s//2+1))-1)).bit_length()
    return b,s,g
for A in range(3,B+1,2):
    d=2*A-S[A]
    if not 2<=d or d*d>A: continue
    for q in range(max(3,A//d-7),A//d+9):
        if not prime(q) or A%q==0:continue
        E=S[A]-d*q
        if E<=0:continue
        b,s,g=bitsets(A)
        if not g or not s>=2*g or E<g:continue
        if q<max(d+2*g-1,(d+3*g-2+d-2)//(d-1)):continue
        if not s-g<d*q<A+g:continue
        if b>>E&1 or (E>=A and b>>(E-A)&1):continue
        assert g<=E-q<=s-g and b>>(E-q)&1
        found.append((A,q,d,g,E,E-q))
        if len(found)>=8:break
    if len(found)>=8:break
print('Singleton one-coin cases, E not attainable entirely inside A:',found)
