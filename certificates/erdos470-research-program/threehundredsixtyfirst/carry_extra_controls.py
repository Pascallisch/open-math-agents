from carry_lattice import verdict,physical,divisors,sums,lattice
from math import isqrt,gcd
yes=[]; no=[]
for p in range(107,315,2):
    if any(p%r==0 for r in range(3,isqrt(p)+1,2)):continue
    complete,n,C,w=verdict(315,3,p)
    (yes if complete else no).append(p if complete else (p,w))
assert len(yes)==37 and max(yes)==311 and no==[(313,(1,627))]
print('fixed A=315 complete all heights:',yes)
print('fixed A=315 first failure:',no)
A,p,q=315,223,107
N=A*p*q
E=sum(divisors(N))-2*N
assert N==7516215 and E==63378
assert p>(sum(divisors(A))//3)+1
assert p>104 and q>104 and verdict(A,3,p)[0]
for r in (3,5,7,p,q):
    J=N//r
    assert sum(divisors(J))<2*J
D=divisors(A*p)[:-1]
cache=[1]
for x in D:cache.append(cache[-1]|(cache[-1]<<x))
tail=E
res=[]
for i in range(len(D)-1,-1,-1):
    if not ((cache[i]>>tail)&1):
        tail-=D[i]
        res.append(D[i])
assert tail==0 and sum(res)==E
print('strict primitive abundant control',N,'excess',E,'distinct proper coins',sorted(res))
# Look for actual delayed positive-height failures without inventing a cutoff on the graph.
for A in range(9,900,2):
    ds=divisors(A)
    sig=sum(ds)
    if sig>=2*A:continue
    for h in divisors(gcd(A,sig))[1:]:
        T=sig-A
        P=sums(ds[:-1]); M=lattice(h,0,T)
        if P&M!=M:continue
        s=T//h
        for p in range(max(s+2,7)|1, min(A+10,sig+1),2):
            if gcd(p,A)!=1 or any(p%r==0 for r in range(3,isqrt(p)+1,2)):continue
            if sig//(p-1)>20:continue
            b,tp=physical(A,p,1)
            if b&lattice(h,0,tp)!=lattice(h,0,tp):continue
            complete,n,C,w=verdict(A,h,p)
            if not complete and w[0]>1:
                u,x=w
                Q,Qsum=physical(A,p,u)
                assert x%h==0 and x<=Qsum and ((Q>>x)&1)==0
                print('delayed control core, lattice, prime, state count, height, missing',A,h,p,n,u,x)
                raise SystemExit(0)
print('no delayed failure among these illustrative controls')
