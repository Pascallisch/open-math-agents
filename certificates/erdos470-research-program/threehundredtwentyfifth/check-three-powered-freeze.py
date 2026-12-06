"""Actual abundant arithmetic controls of the three-powered exponent freeze."""
from array import array
from itertools import combinations,product

L=6000
sigma=array('I',[0])*(L+1)
for t in range(1,L+1,2):
    for B in range(t,L+1,2*t):
        sigma[B]+=t
counts={}
for p,q,r in combinations((3,5,7,11,13,17,19),3):
    P=1+r+r*r
    for B in range(1,L+1,2):
        S=sigma[B]
        if B%p==0 or B%q==0 or B%r==0 or S>=2*B:
            continue
        alpha=(p-1)*(q-1)
        K=2*B*alpha
        G=K-S*p*q
        assert G
        for a,b in product((3,5),(3,5)):
            X,Y=p**a,q**b
            S12=S*sum(p**i for i in range(a+1))*sum(q**i for i in range(b+1))
            D=2*B*X*Y-S12
            E=S12*sum(r**i for i in range(4))-2*B*X*Y*r**3
            if D<=0 or E<=0:
                continue
            C=S*p*X+S*q*Y-S
            assert alpha*D==G*X*Y+C
            assert X*Y*((K-G*r)*P-G)==C*(r*P+1)+alpha*E
            if G<0:
                assert X*(-G)<2*S*q or Y*(-G)<2*S*p
                label='negative saturation'
            else:
                R=2*((K-1-G)//(2*G))+1
                k=K-G*R
                assert k>0 and r<=R
                if r<R:
                    Z=13*k+25*G
                    F=13*R+1
                    label='interior'
                else:
                    L0=R*R+R+1
                    while k*L0<=G:
                        L0=L0*R*R+R+1
                    assert L0<=P
                    Z=k*L0-G
                    F=R*L0+1
                    label='outer endpoint'
                assert Z*X*Y<=F*(S*p*X+S*q*Y)+alpha*E
                assert Z*X*q**3<=2*(F*S*q*q**3+alpha*E) or Z*Y<=2*F*S*p
            counts[label]=counts.get(label,0)+1
assert set(counts)=={'negative saturation','interior','outer endpoint'}
print('actual three-powered freeze controls by arm',sorted(counts.items()))
