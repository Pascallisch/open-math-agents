"""Check exact integer reductions and a parity control for the cofactor-gap theorem."""
from math import gcd, isqrt

def primes(n):
    return [p for p in range(3, n+1, 2) if all(p%d for d in range(2,isqrt(p)+1))]

def covered(b,c,q,e):
    a=2*b-c
    d=2*b-c*q
    s=(q**e-1)//(q-1)
    h=d*s-c
    assert h==a*(q*s+1)-2*b*q**e
    if h<=0 or b*h>q**e:
        return 0
    # Construct divisor subsets sufficient for the excluded cases. Values
    # here are normalized by g; their products with g are proper divisors.
    if h==1:
        coins=[1]
    elif d==c==1:
        coins=[q**j for j in range(1,e)]
    elif b*h==q**e:
        coins=[h]
    else:
        raise AssertionError((a,b,c,q,e,h))
    full=b*q**e
    assert sum(coins)==h and len(set(coins))==len(coins)
    assert all(0<t<full and full%t==0 for t in coins)
    return 1

ps=primes(512)
rational=certified=0
for b in range(3,256,2):
    for q in ps:
        if q>=2*b:break
        if b%q==0:continue
        for c in range(1, (2*b-1)//q+1):
            if gcd(b,c)>1:continue
            for e in range(1,9):
                rational+=1
                certified+=covered(b,c,q,e)
assert certified>0
print('Reduced odd-denominator rational controls:',rational,'at/below threshold:',certified)
assert 13*(1+5+25)-16*25==3 and 8*3<25
print('Even-denominator parity control: (a,b,q,e,h)=(13,8,5,2,3)')
limit=10000
sig=[0]*(limit+1)
for n in range(1,limit+1):
    for multiple in range(n,limit+1,n):
        sig[multiple]+=n
count=0
for v in range(3,limit+1,2):
    if sig[v]>=2*v:continue
    g=gcd(v,sig[v])
    b=v//g
    c=(2*v-sig[v])//g
    for q in ps[:12]:
        if v%q==0 or c*q>=2*b:continue
        for e in (1,2,3,4,6):
            h=(sig[v]*((q**(e+1)-1)//(q-1))-2*v*q**e)//g
            assert h==(2*b-c*q)*((q**e-1)//(q-1))-c
            covered(b,c,q,e)
            count+=1
print('Odd deficient cofactor and fresh-prime-power controls:',count)

v=3**2*7**2*11**2*13**2
s=13*57*133*183
g=2*v-s
assert g==819 and 2*(v//g)-3 == 97*227
assert v%21==v%1617==0 and 21+1617==2*g
print('Deficient-perfect control: g=819, formal exterior base=97*227, excess represented by 21+1617')
