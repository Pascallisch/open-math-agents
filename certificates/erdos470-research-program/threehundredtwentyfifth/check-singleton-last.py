"""Actual arithmetic controls for the union-of-two-height-arms lemma."""
from array import array
from itertools import combinations,product
from math import isqrt
L=20_000
S=array('I',[0])*(L+1)
for d in range(1,L+1,2):
    for B in range(d,L+1,2*d):
        S[B]+=d
n=[0,0]
for p,q in combinations((3,5,7,11,13,17),2):
    alpha=(p-1)*(q-1)
    for B in range(1,L+1,2):
        s=S[B]
        if s>=2*B or B%p==0 or B%q==0:
            continue
        K=2*B*alpha
        G=K-s*p*q
        assert G
        for a,b in product((3,5),(3,5)):
            X,Y=p**a,q**b
            sig=s*sum(p**i for i in range(a+1))*sum(q**i for i in range(b+1))
            D=2*B*X*Y-sig
            if D<=0:
                continue
            r=(sig-1)//D
            if not (q<r<10000 and r%2 and B%r and all(r%f for f in range(3,isqrt(r)+1,2))):
                continue
            E=sig-D*r
            assert E>0 and D*alpha==G*X*Y+s*p*X+s*q*Y-s
            if G<0:
                assert X*(-G)<2*s*q or Y*(-G)<2*s*p
            else:
                R=2*((K-1)//(2*G))
                k=K-G*R
                w=max(0,alpha*E-R*s)
                assert r+1<=R
                assert k*X*q**3<=2*(R*s*q*q**3+w) or k*Y<=2*R*s*p
            n[G>0]+=1
assert all(n)
print('actual positive-excess singleton-last controls, G<0/G>0',n)
