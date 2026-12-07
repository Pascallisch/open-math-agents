from math import gcd

def valuation(n,p):
    assert n>0
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k

def sigma_power(p,e):
    return (p**(e+1)-1)//(p-1)

p=241
assert all(p%j for j in range(2,16))
assert 2**12+1==17*p
assert pow(2,24,p)==1 and all(pow(2,k,p)!=1 for k in (8,12))
assert pow(2,p-1,p*p)!=1
for w, expected in [(0,1),(1,0),(3,1)]:
    c=p**w
    N=c*(2**12+1)**2
    sigma=sigma_power(17,2)*sigma_power(p,2+w)
    E=sigma-2*N
    assert valuation(2*N+E,3)==valuation(3+w,3)==expected
    assert bool(gcd(12*c,4097)>1)==bool(w)
    assert 1-int(w%3!=0)-valuation(sigma,3)<=0
    print('cofactor 241^',w,'output valuation',expected,'excess',E)
