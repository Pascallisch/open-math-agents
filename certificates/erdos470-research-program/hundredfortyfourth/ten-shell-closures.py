from math import gcd,isqrt,prod
from bisect import bisect_left,bisect_right
MAX=6000
P=[p for p in range(3,2*MAX+2,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

def divs(C):
    lo=[d for d in range(1,isqrt(C)+1) if C%d==0]
    return lo+[C//d for d in lo[::-1] if d*d!=C]

def sigma_bound(S,C,qs):
    return S*prod(qs)>2*C*prod(q-1 for q in qs)

attempt=[0,0,0]; closed=[]; remaining=[]
for C in range(15,MAX,2):
    D=divs(C);S=sum(D);s=S-C
    if s>=C:continue
    A=1;tot=0;delta=0
    for d in D[:-1]:A|=A<<d;delta=max(delta,d-tot);tot+=d
    F=(((1<<(s//2+1))-1)&~A).bit_length();U=s-F;W=U-F+1
    if W<10 or len(D)<3:continue
    Q,R=W+1,2*W+1
    pool=[q for q in P[bisect_left(P,Q):bisect_right(P,R)] if C%q]
    if len(pool)<2:continue
    z,y=S,2*C;m=None
    for i,q in enumerate(pool,1):
        z*=q;y*=q-1
        if z>y:m=i;break
    if m is None or m<2:continue
    attempt[0]+=1
    pmin=D[1];pmax=max(p for p in P if C%p==0); beta=R+(m-1)*Q
    if beta<pmax*R or (S-1)*beta<R*R*max(1,delta):continue
    attempt[1]+=1
    for k in range(1,(m+1)//2):
        Dmax=max(sum(pool[j:j+k+1])-sum(pool[j+m-k:j+m]) for j in range(len(pool)-m+1))
        if Dmax<=W:break
    else:continue
    edge=m-2*k; lower=W+2*k*(m-k)
    if lower+edge*Q<C or lower+(edge-pmin)*(Q if edge>=pmin else pool[-m])<0:continue
    attempt[2]+=1
    amax=F+sum(pool[-m:-m+k]);d=gcd(S,2*C);g=S//d;Y=A|(A<<C)
    assert C*Q**m>amax
    rem=[]; proof={}
    for E in range(d,amax,d):
        if (Y>>E)&1 or (E%2 and isqrt(C)**2!=C) or (S%4==0 and E%4!=2):
            proof[E]='old sum or parity';continue
        gg=gcd(g,E//d)
        # The retained odd divisor test is only sufficient: it may ignore 2.
        if any(gg%p==0 and p not in pool for p in P if p<=gg):
            proof[E]='exact divided equation requires absent prime';continue
        poss=[q for q in pool if q>E or not(Y>>(E-q)&1)]
        if not sigma_bound(S,C,poss):
            proof[E]='repairing singleton exclusion leaves deficient saturation';continue
        rem.append(E)
    if rem:remaining.append((C,len(rem)))
    else:closed.append((C,Q,R,m,k,amax))
assert attempt==[83,41,41] and len(remaining)==31
assert [x[0] for x in closed]==[405,585,735,855,1125,1215,2295,3105,3375,5145]
print('saturation-capable shells / row-ratio candidates / full-fold parameters:',attempt)
print('closed at all excess, format C,Q,R,m_floor,k0,A_max:')
for x in closed:print(*x)
print('other full-fold shells with unclosed low targets:',len(remaining))
