# Checks of the C14 split lemmas on brute-force solutions of a*sigma(K) = (a+1)K - 1 (small a, any primes):
# (i) a*sigma(K) + 1 = (a+1)K, so the g = 1 closure prime is (a+1)K;
# (ii) for every split K = A * B (A a unitary divisor, L = primes of B), Lambda = I(A) prod_L p/(p-1) >= (a+1)/a,
#      with Lambda - (a+1)/a >= 1/(a A prod_L (p-1)) whenever Lambda != (a+1)/a.
from fractions import Fraction as F
from itertools import combinations
from sympy import factorint, divisors
sols={4:[5,25,77,125,625],6:[7,49,97783,889399*32257],12:[13,169,2197],2:[3,9,27],1:[2,4,8]}
n=0
for a,Ks in sols.items():
    T=F(a+1,a)
    for K in Ks:
        assert a*sum(divisors(K))==(a+1)*K-1 and a*sum(divisors(K))+1==(a+1)*K
        f=factorint(K); ps=list(f)
        for r in range(len(ps)+1):
            for Lset in combinations(ps,r):
                A=1
                for p in ps:
                    if p not in Lset: A*=p**f[p]
                Lam=F(sum(divisors(A)),A)
                den=1
                for p in Lset: Lam*=F(p,p-1); den*=p-1
                if r==0: continue   # A = K itself: I(K) < T trivially
                assert Lam>=T, (a,K,Lset)
                if Lam!=T: assert Lam-T>=F(1,a*A*den)
                n+=1
print(f"split lemma checked on {n} splits of {sum(len(v) for v in sols.values())} solutions (a in {sorted(sols)})")
