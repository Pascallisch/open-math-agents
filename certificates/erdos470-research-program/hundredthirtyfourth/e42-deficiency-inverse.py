"""Exact repeated-block inverse for 0<Delta<=10**7 in the rough E42 lane."""
from math import isqrt, gcd
from collections import Counter
LIMIT=10_000_000
counts=Counter()
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def fact(n):
    a=[]
    for p in range(2,isqrt(n)+1):
        if p*p>n:break
        k=0
        while n%p==0:n//=p;k+=1
        if k:a.append((p,k))
    if n>1:a.append((n,1))
    return a
def s_square(f):
    r=1
    for p,e in f:r*=(p**(2*e+1)-1)//(p-1)
    return r
# Independently check the small-prime forcing step.
ps=primes(isqrt(LIMIT+7))
assert [p for p in ps if 43<=p<103 and p%3==1 and pow(p%13,6,13)==1]==[43,61,79]
assert (44%11,62%31,80%5)==(0,0,0)
assert pow(105%11,5,11)==10 and pow(105%31,15,31)==30
hits=[]
for q in ps:
    if q<103:continue
    a=3
    while (L:=(q**a-1)//(q-1))<=LIMIT+7:
        counts['q,a']+=1
        for K in range(1,(LIMIT+7)//L+1):
            counts['q,a,K']+=1
            delta=K*L-7
            assert 0<delta<=LIMIT
            num=K*(q*L+1)-7*q
            B,r=divmod(num,15)
            if r:continue
            H=isqrt(B)
            if H*H!=B:continue
            counts['arithmetic square']+=1
            f=fact(H)
            if gcd(q,H)!=1 or any(p<=42 for p,e in f):continue
            counts['rough fresh square']+=1
            S=s_square(f)
            if 15*B-13*S!=delta:continue
            assert 13*S*(q*L+1)-15*B*q**a==7
            hits.append((q,a,K,H,delta))
        a+=2
assert not hits
print(dict(counts),'hits:',hits)
