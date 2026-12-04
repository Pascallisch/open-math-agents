"""Independent elementary checks for the composite-Mersenne obstruction."""
from math import prod

def factors(n):
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            n//=p
            f[p]=f.get(p,0)+1
        p=3 if p==2 else p+2
    if n>1:f[n]=1
    return f

def sigma(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factors(n).items())

positives=set();total=success=0
for j in range(2,17):
    m=2**j-1
    prime=factors(m)=={m:1}
    for k in range(1,350,2):
        n=m*k
        total+=1
        if all(p==2 or j%p==0 for p in factors(sigma(n))):
            assert prime and n%(m*m)
            positives.add(j);success+=1
assert positives=={2,3,5,7,13} and sigma(63)==104
assert sigma(19635)==41472 and 19635%7==0
print('Inputs',total,'supported outputs',success,'positive lengths',sorted(positives))
