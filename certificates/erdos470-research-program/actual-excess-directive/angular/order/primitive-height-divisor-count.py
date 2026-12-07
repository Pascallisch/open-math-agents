"""Exhaustive bounded regression for the saturation signs and the distinguished-prime theorem."""
from math import prod
limit=250000
small=list(range(limit+1))
for v in range(2,int(limit**0.5)+1):
    if small[v]==v:
        for m in range(v*v,limit+1,v):
            if small[m]==m:
                small[m]=v
sigma=[0,1]+[0]*(limit-1)
primitive=odd=large_prime_checks=odd_block_checks=0
for N in range(2,limit+1):
    n=N
    blocks=[]
    while n>1:
        p=small[n]
        a=0
        while n%p==0:
            n//=p
            a+=1
        blocks.append((p,a))
    sigma[N]=prod((p**(a+1)-1)//(p-1) for p,a in blocks)
    if sigma[N]<=2*N or any(sigma[N//p]>=2*(N//p) for p,a in blocks):
        continue
    primitive+=1
    odd+=N%2
    for p,a in blocks:
        if p==2:
            continue
        tail=[(r,b) for r,b in blocks if r!=p]
        k=len(tail)
        assert k>0
        R,U,divisors=1,1,1
        for r,b in tail:
            L=2*(p-1)*R-p*U
            assert L>0 and r+1<2*k*p*U
            R*=r**b
            U*=sigma[r**b]
            divisors*=b+1
            L=2*(p-1)*R-p*U
            assert L%p!=0
            if L<0:
                break
        assert L<0 and 0<(-L)*p**(a-1)<U
        assert 2*k*p**a<(2*k*p)**divisors
        if p>=4*k*(k+1):
            assert a+1<=divisors
            large_prime_checks+=1
        odd_block_checks+=1
print('N <=',limit,'strictly primitive abundant',primitive,'odd',odd)
print('odd distinguished block checks',odd_block_checks,'checks above base threshold',large_prime_checks)
