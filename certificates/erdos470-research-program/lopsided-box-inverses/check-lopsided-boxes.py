"""Exact synthetic width and box checks, not checks of recovered seed existence."""
from fractions import Fraction as R
D=210;K=8065;W=105*K;sW=W-D
L=K*(1+8064*10**6);M=105*L;F=10**6
S=D*(L-1);A0=S-M-2*F+1
assert A0>=630*(F+D)
boxes=((2,1),(2,2),(3,1),(3,2),(2,3))
checked=0
for t in (2,20,10000,100000):
    P=L+t;d=D*(t+1)
    for r in (sW//2+1, sW+100, 10**6, L//(2*t)):
        Q=P*r+1
        if not R(sW,2)<R(Q,P)<R(L,t):continue
        assert 209*P<=S-2*F+1<210*P
        SX=S*(P+1);G=F+4*Q
        assert SX-7*Q-2*F+1>=210*Q and G<SX-F
        assert S*Q>=210*P*P and S*P*P>=d*Q and S*P*Q>=210*Q*Q
        for a,b in boxes:
            w=P**a*Q**b
            B=S*(1+P+Q)-2*G+1
            total=1+P+Q
            for n in range(2,a+b):
                for z in sorted(P**i*Q**(n-i) for i in range(a+1) if 0<=n-i<=b):
                    assert B>=210*z,(t,r,a,b,z)
                    B+=S*z;total+=z
            assert total+w==sum(P**i*Q**j for i in range(a+1) for j in range(b+1))
            E=S*total-D*w
            assert (B>=D*w)==(E>=2*G-1)
            checked+=1
assert checked
print(checked,"exact synthetic lopsided row and top-overlap schedules")
print("These are integer width checks, not actual recovered predecessors or candidates.")
