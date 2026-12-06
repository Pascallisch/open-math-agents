"""Literal small controls and signed exact middle-power endpoint controls."""
from array import array
from math import gcd,isqrt

def factors(n):
    r={}
    for p in range(3,isqrt(n)+1,2):
        if p*p>n:
            break
        e=0
        while n%p==0:
            e+=1
            n//=p
        if e:
            r[p]=e
    if n>1:
        r[n]=1
    return r

L=500_000
V=array('I',[0])*(L+1)
for d in range(1,L+1,2):
    for n in range(d,L+1,2*d):
        V[n]+=d
rows=[]
for n in range(1,L+1,2):
    if V[n]-2*n!=6:
        continue
    odd=[(p,a) for p,a in factors(n).items() if a%2]
    if len(odd)==3:
        rows.append((n,tuple(a for p,a in odd)))
assert rows==[(8925,(1,1,1)),(32445,(1,1,1))]
print('literal E6 three-marked profiles',L,rows)

primes=[q for q in range(3,98,2) if all(q%t for t in range(3,isqrt(q)+1,2))]
total={}
for B in range(1,15000,2):
    S=1
    for p,a in factors(B).items():
        S*=sum(p**j for j in range(a+1))
    d=2*B-S
    if d<=0:
        continue
    for q in primes:
        if B%q==0:
            continue
        A=d*q-2*B
        assert A
        K=2*B*(q-1)
        for a in (3,5,7):
            X=q**a
            S1=S*sum(q**i for i in range(a+1))
            D=2*B*X-S1
            if D<=0:
                continue
            lo=max(q+2,(S1-S+D-1)//D)|1
            hi=min(100001,(S1+S)//D)
            for r in range(lo,hi+1,2):
                if B%r==0 or any(r%f==0 for f in range(3,isqrt(r)+1,2)):
                    continue
                E=S1*(r+1)-2*B*X*r
                assert abs(E)<=S
                F=(q-1)*E
                assert (A*X+S)*(r+1)==K*X-F
                assert d*(q-1)*(q+2)<2*S*(q+1)
                if A<0:
                    assert (2*B)//d==q and 2*B%d
                    assert X<=(S-1)//(-A)
                else:
                    R=2*((K-1)//(2*A))
                    assert K*S+A*F>0 and r+1<=R
                    U=S*R+F
                    k=K-A*R
                    assert X<=U//k and U-k*X==(R-r-1)*(A*X+S)
                key=(('A<0' if A<0 else 'A>0'),('E<0' if E<0 else 'E>0' if E>0 else 'E=0'))
                total[key]=total.get(key,0)+1
assert all(total.get((aa,ee),0) for aa in ('A<0','A>0') for ee in ('E<0','E>0'))
print('actual signed controls',sorted(total.items()))
