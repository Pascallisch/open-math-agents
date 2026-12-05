from math import isqrt,prod
from itertools import combinations

def ds(n):
    lo=[x for x in range(1,isqrt(n)+1) if n%x==0]
    return lo+[n//x for x in reversed(lo) if x*x!=n]

def sums(vals,n):
    b=1
    for v in vals:
        if v>n:continue
        b|=b<<v
    return b

limit=6000
qis=[q for q in range(3,limit,2) if all(q%d for d in range(3,isqrt(q)+1,2))]
cores=cases=missing=overlap=0; first=None; first_extra=None
for M in range(3,limit,2):
    divs=ds(M);s=sum(divs[:-1]);g=M-s
    if g<=0:continue
    S=M+s;A=sums(divs[:-1],s);Y=A|(A<<M)
    H=((1<<(s//2+1))-1)&~A
    F=H.bit_length();L=s-2*F+1
    if F==0 or L<3:continue
    hs={i for i in range(F) if H>>i&1};cores+=1
    for p in qis:
        if p>L:break
        if M%p==0 or F>=3*p:continue
        cases+=1
        V=Y|(Y<<p);mask=(1<<(3*p))-(1<<F)
        holes=mask&~V
        predicted=0
        lo=s+p+1;hi=min(M-1,3*p-1)
        if lo<=hi:
            predicted|=((1<<(hi+1))-(1<<lo))
            assert s+1<2*p and p<=g-2
            overlap+=1
            if first_extra is None:first_extra=(M,p,lo)
        else:assert not(s+1<2*p and p<=g-2)
        for h in hs:
            if 2*p>s-h and (0<p-h<g or p-h-g in hs):
                w=p+s-h
                predicted|=(1<<w)|(1<<(S+p-w))
        assert holes==predicted&mask,(M,p,F,hex(holes),hex(predicted&mask))
        missing+=holes.bit_count()
        if holes and first is None:first=(M,p,(holes&-holes).bit_length()-1)

# Direct truncated subset reconstruction for a real first-pivot hole, with
# arbitrary small tails and two different exponent profiles.
M,p,n=105,37,107
D=ds(M);s=sum(D[:-1]);A=sums(D[:-1],s);F=(((1<<(s//2+1))-1)&~A).bit_length();L=s-2*F+1
Y=A|(A<<M);assert p<=L and F<=n<3*p and not (Y|(Y<<p))>>n&1
later=[q for q in qis if p<q<=n]; families=0; actual=[]
for k in range(3):
    for qs in combinations(later,k):
        base=all(not Y>>(n-q)&1 for q in qs)
        for a in (1,2):
            values=D
            for q in (p,)+qs:
                values=[v*q**j for v in values for j in range(a+1) if v*q**j<=n]
            represented=sums(values,n)>>n&1
            assert bool(represented)==(not base),(qs,a)
        if base:actual.append(qs)
        families+=1
print('odd M<6000, eligible cores',cores,'pivot pairs',cases,'missing targets',missing,'gap overlaps',overlap)
print('first actual low-band hole',first,'first extra gap overlap',first_extra)
print('105·37 target 107 with up to two later bare primes: families',families,'preserving examples',actual[:12])
