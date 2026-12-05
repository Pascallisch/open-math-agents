"""Exact formula replay on synthetic normalized L,K; no actual seed is inferred."""
from sympy import isprime

D=210
K=8065
W=105*K
count=0
passed=None
for u in range(1000,1020):
    U=8064*u+1
    L=K*U
    M=105*L
    S=D*(L-1)
    assert K%8064==L%8064==1
    for t in range(2,400,2):
        P=L+t; n=t+1; d=D*n
        A=S*(P+1)-P*W
        q=A//d+1
        E=S*(P+1)-d*q
        assert E%210==0
        strict=[x for x in range(q-2,q+3) if P*W-d<S*(P+1)-d*x<P*W]
        assert strict==([q] if A%d else [])
        if (L-1)*(2*L-K)%n==0:
            assert E==P*W-105*n and E%4==0
        if strict and E%4==2 and q>E and q> P*(W-210)//2 and q*t<L*P:
            if passed is None and isprime(P) and isprime(q):
                passed=(K,L,t,P,q,E)
        count+=1
assert passed
print(count,"exact candidate uniqueness and residue tests")
print("Synthetic prime inverse control (K,L,t,P,Q,E):",*passed)
print("The synthetic M is not assumed to satisfy recovered-core divisor-sum or deficiency hypotheses.")
