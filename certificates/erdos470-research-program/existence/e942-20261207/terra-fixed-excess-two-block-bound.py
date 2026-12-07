from math import gcd,isqrt
from fractions import Fraction as F

def is_prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def sig(p,e):return sum(p**j for j in range(e+1))
for p,q,A,B in [(3,2693,89,133),(5,29,17,22)]:
    assert is_prime(p) and is_prime(q) and p<q and gcd(A,B)==1 and gcd(2*B,p*q)==1 and A<B
    P=p**4;Q=q**2
    C=A*sig(p,4)*sig(q,2)-B*P*Q
    deletion_p=A*sig(p,3)*sig(q,2)-B*(P//p)*Q
    deletion_q=A*sig(p,4)*sig(q,1)-B*P*q
    assert C>0 and deletion_p<0 and deletion_q<0
    J=A*p*q-B*(p-1)*(q-1);lam=(B-A)*p-B
    assert J>=1 and lam!=0
    assert J*P*Q==A*(p**5+q**3-1)+C*(p-1)*(q-1)
    assert F(J)<F(A*p,q*q)+F(A*q,p**4)+F(C,p**3*q)
    if lam<0:
        assert P<A and q<B*P and P*Q<B**5
        case='negative_lambda'
    else:
        assert q<B*p and p<2*B and P*Q<max(96*B**6,9*C*C)
        case='positive_lambda'
    print(f'{case} p={p} q={q} A={A} B={B} C={C} lambda={lam} J={J} delete_p={deletion_p} delete_q={deletion_q} product={P*Q}')
