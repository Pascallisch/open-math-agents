"""Exact integer controls for R373. No claimed solution."""
from math import gcd,isqrt

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def factors(n):
    out=[]
    for d in range(2,isqrt(n)+1):
        if d*d>n:break
        while n%d==0:out.append(d);n//=d
    if n>1:out.append(n)
    return out
def leg(a,p):
    s=pow(a%p,(p-1)//2,p)
    return -1 if s==p-1 else s
def sigma(x,a):return (x**(a+1)-1)//(x-1)

D=16485
P=317
factors4=[11,311,2961121]
assert all(map(prime,factors4))
assert sigma(317,4)==11*311*2961121
print('minimum e=4 fixed signs:',[(x,leg(-D,x)) for x in factors4])
assert [leg(-D,x) for x in factors4]==[1,-1,1]
assert leg(D,79)==-1 and 631+1==8*79

assert 26*388385643 % 317**4 == -12403 % 317**4
assert [leg(631,q) for q in factors4]==[1,1,-1] and leg(631,13)==-1
assert 631%24==7 and 7*13%24==19

# Division-free comparison of the two exact residuals on
# synthetic products, not planted solutions of E942.
for e in range(1,24):
    for r in (631,947,953):
        for a in (1,2,3):
            V=r**a; S=sigma(r,a)
            diff=104*sigma(P,e)*S-105*P**e*V-157
            K=8242*S-8295*V
            assert 79*diff==P**e*K-26*S-12403
            assert P**e*(K%P)%P==0 and gcd(K,P)==1
    if e%2==0:
        assert 11*pow(P**e,-1,32)%32==(11+4*e)%32
        assert (-pow(P**e,-1,13))%13==(-1)**(e//2+1)%13

counts=[0,0,0,0]
survivors=[]
for r in range(943,100001,2):
    if not prime(r): continue
    counts[0]+=1
    if r%24!=19 or leg(r,13)!=1 or r%317==316 or gcd(r+1,D)>1:continue
    counts[1]+=1
    odd=r+1
    while odd%2==0:odd//=2
    if any(leg(D,q)!=1 for q in set(factors(odd))):continue
    counts[2]+=1
    assert leg(r+1,3)*leg(r+1,5)*leg(r+1,7)*leg(r+1,157)==1
    if any(leg(r,q)!=leg(-D,q) for q in factors4):continue
    counts[3]+=1
    survivors.append(r)
assert counts==[9432,386,130,16]
print('scope 943..100000: prime, elementary, one-block norm, e=4-mask counts',counts)
print('surviving local profiles',survivors)
