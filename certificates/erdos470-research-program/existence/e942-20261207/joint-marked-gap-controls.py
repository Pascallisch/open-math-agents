"""Exact linked-gap identities, both character sources, and the resonance boundary."""
from math import gcd, prod


def block(p,h):return (p**(h+1)-1)//(p-1)


def gap_identity(a,b,c,p,q,u,v,sT,T):
    V=v*T
    sV=(q*v-1)//(q-1)*sT
    k=p*a*sV-b*(p-1)*V
    d=p*q*a*sT-b*(p-1)*(q-1)*T
    F=p*u+q*v-1
    assert u*k==a*sV+c*(p-1)
    assert d*u*v==a*sT*F+c*(p-1)*(q-1)
    assert (q-1)*k*F-d*v*(q*v-1)==c*p*(p-1)*(q-1)
    return k,d


for p,q,e,f,T,sT in [(3,5,2,3,49,57),(5,7,3,2,11*13,12*14),
                       (11,13,2,2,17**3,block(17,3)),(317,631,4,7,967*997,968*998)]:
    u,v=p**e,q**f
    N=u*v*T
    sN=block(p,e)*block(q,f)*sT
    a,b=N+1,sN
    c=sN
    assert a*sN==b*N+c
    k,d=gap_identity(a,b,c,p,q,u,v,sT,T)
    assert k>0 and d>0
    print("true induced input",p,q,e,f,"nested gap identity",True)

C=3906945
L=12403
for e,f in [(4,1),(6,3),(10,7),(16,25),(30,28)]:
    u,v=317**e,631**f
    M=104*block(317,e)*block(631,f)
    T0=-157*pow(105*u*v,-1,M)%M
    for j in range(20):
        T=T0+j*M
        sT=(105*u*v*T+157)//M
        k,d=gap_identity(104,105,157,317,631,u,v,sT,T)
        assert k%4==0 and d%8==0
        k//=4;d//=8
        assert 315*k*(317*u+631*v-1)-d*v*(631*v-1)==315*317*L
        assert (d*u*v-C)%sT==0 and (k*u-L)%sT==0
        assert gcd(5*7,k*d)==1
print("E942 forced-sum pins",100,"linked identity and both output congruences")
# The unnormalized generic resonance can be a real infinite S-unit ray.
# p=3, q=2, v=2, c=1 gives k=c*p*(p-1)/(q*v-1)=2 and d=u.
for e in range(1,23):
    u=3**e
    assert 2*(3*u+4-1)-u*2*(4-1)==6
print("generic resonance control: v=2, k=2, d=u=3^e; 22 checks")
