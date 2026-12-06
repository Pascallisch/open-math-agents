"""Independent reverse traversal, additive sigma sieve on the proved cofactor cap."""
from math import isqrt
from array import array
limit,E=1000,6
cap=(limit*(limit+E-1)+1)//2
sigma=array('I',[0])*(cap+1)
for d in range(1,cap+1,2):
    for n in range(d,cap+1,2*d):
        sigma[n]+=d
def isprime(q):
    return q>=3 and q%2 and all(q%d for d in range(3,isqrt(q)+1,2))
hits=[]
for H in range(1,cap+1,2):
    S=sigma[H]
    D=2*H-S
    if not 1<=D<=limit:
        continue
    upper=(2*H-1)//D
    lower=max(3,(2*H-(D+E)//4+D-1)//D)
    for q in range(lower,upper+1):
        if H%q==0 or not isprime(q):
            continue
        C=q*S-2*H*(q-1)
        assert C==2*H-q*D and C>0
        A=S+E*(q-1)
        if A%C:
            continue
        R=A//C
        if R%(q*q):
            continue
        a=0
        W=R
        while W%q==0:
            W//=q
            a+=1
        if W!=1:
            continue
        assert a>=2 and R==q**a and S*((q*R-1)//(q-1))==2*H*R+E
        hits.append((D,H,q,a,H*R))
assert hits==[(138,357,5,2,8925)]
print("Reverse additive sigma sieve checked all odd cores H through",cap)
print("Only exact (delta,H,q,a,N):",hits)
