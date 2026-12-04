"""Check simultaneous congruences on actual divisor sums with overlapping suppliers."""
from math import gcd
from sympy import divisor_sigma, primefactors, primerange

count = reduced = abundant = 0
for p in primerange(3,180):
    F = 1+p+p*p
    for q in primerange(3,180):
        if p == q:
            continue
        G = sum(q**i for i in range(5))
        for r in map(int,primefactors(gcd(F,G))):
            if r == 2:
                continue
            s,t = F//r,G//r
            for T in (1,3,9,45,945,1575,6435,81081,15015):
                if gcd(p*q,T)>1:
                    continue
                N = p*p*q**4*T
                sigma_T = int(divisor_sigma(T))
                E = F*G*sigma_T-2*N
                assert E == int(divisor_sigma(N))-2*N
                assert (2*T+E*p*q)%r == 0
                v=(2*T+E*p*q)//r
                D=(p-1)*s+(q-1)*t
                assert (E*p*q*D-v)%r == 0
                Z=(E*p*q*D-v)//r
                assert p*q*s*t*sigma_T == (v*r-E*p*q)*(p-1)*(q-1)*s*t+v*D-Z
                z=Z-E*s*s*q
                assert (Z+s*v)%p == 0 and (z+t*v)%q == 0
                j,k=(Z+s*v)//p,(z+t*v)//q
                count+=1
                abundant+=E>0
                if gcd(p,t)==gcd(q,s)==1:
                    assert (j-s*v)%t==0 and (k-t*v)%s==0
                    A,B=(t*v-k)//s,(s*v-j)//t
                    assert (v*v-A*B)*s*t==v*j*t+v*k*s-j*k
                    reduced+=1
assert reduced>0 and abundant>0
print('complete divisor-sum controls',count,'eligible simultaneous reductions',reduced,'positive excess',abundant)
