from fractions import Fraction as F
from math import gcd

def sig(p,e):return sum(p**j for j in range(e+1))
p,q=3,5
profiles=[(1,1),(2,1),(5,2),(3,3),(4,2),(3,2),(6,5)]
for a,b in profiles:
    P=p**a;R=q**b
    low=F(P*R,sig(p,a)*sig(q,b))
    high=min(F((P//p)*R,sig(p,a-1)*sig(q,b)),F(P*(R//q),sig(p,a)*sig(q,b-1)))
    for k in range(2,50):
        ratio=(low*(k-1)+high)/k
        A,B=ratio.numerator,ratio.denominator
        if B%p:break
    C=A*sig(p,a)*sig(q,b)-B*P*R;M=max(B,C)
    assert 0<A<B and gcd(A,B)==1 and B%p and C>0
    assert A*sig(p,a-1)*sig(q,b)-B*(P//p)*R<0
    assert A*sig(p,a)*sig(q,b-1)-B*P*(R//q)<0
    J=A*p*q-B*(p-1)*(q-1);lam=(B-A)*p-B
    assert J>0 and lam!=0
    assert J*P*R==A*(p*P+q*R-1)+C*(p-1)*(q-1)
    Up=p*A*sig(q,b)-B*R*(p-1)
    Uq=q*A*sig(p,a)-B*P*(q-1)
    assert Up>0 and Uq>0
    assert P*Up==A*sig(q,b)+C*(p-1)
    assert R*Uq==A*sig(p,a)+C*(q-1)
    assert P*R<(16*M)**6
    print(f'a={a} b={b} A={A} B={B} C={C} lambda={lam} J={J} identity_and_bound=PASS')
print('Rationally planted controls only; no E942 or physical cofactor claim.')
