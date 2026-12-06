from math import gcd,isqrt
from itertools import combinations

def sigma(n):
    return sum(d + (n//d if d*d != n else 0)
               for d in range(1,isqrt(n)+1,2) if n % d == 0)

sign=[0,0]
ramified=0
P=[3,5,7,11,13,17,19]
for A in range(1,161,2):
    C=sigma(A)
    for q in P:
        if A%q==0:
            continue
        avail=[p for p in P if p!=q and A%p]
        for a in range(1,5):
            X=q**a
            M=A*X
            S=sigma(M)
            l=q-1
            w=q*X-1
            m=2*A*l
            g=gcd(X,C)
            h=gcd(S,2*A)
            L=(C//g)*(2*A//h)
            assert L==(C//g)*(m//gcd(w*(C//g),m))
            for u,v in combinations(avail,2):
                N=M*u*v
                z=(u+1)*(v+1)
                E=S*z-2*N
                assert sigma(N)-2*N==E
                if E==0:
                    continue
                sign[E>0]+=1
                ramified+=g>1
                k=q*C*z-m*u*v
                assert X*k==C*z+l*E and w*k==m*u*v+q*l*E
                assert E%(g*h)==0 and L*abs(E)>=2*A*C
                h2=C//g
                # Exhaust one period if small and match the class iff.
                if L<=60:
                    def ok(t):
                        return (X*t-l*E)%C==0 and (w*t-q*l*E)%m==0
                    assert [t for t in range(L) if ok(t)]==[k%L]
                else:
                    assert X*L%C==w*L%m==0
                    assert L%h2==0
print("signed exact cases",sign,"nontrivial gcd cases",ramified)
assert all(sign) and ramified
