"""Claude Duet, E470-C1. Exact checks for Lemma T (fresh prime powers above s-5 cannot make a deficient H abundant).
Lemma T_k: H deficient, d=2H-sigma(H), s=sigma(H)-H, q_1..q_k distinct primes coprime to H with q_i > s-5.
If (1+1/(s-5))^k <= 2H/sigma(H) then H*prod q_i^{a_i} is deficient for all a_i>=1 (strict, since
sigma(q^a)/q^a < q/(q-1) <= (s-4)/(s-5)).  k=2 reduces to g(d)=d(H-d-5)^2-(2H-d)(2H-2d-9) > 0, increasing in d
on [6,(H-5)/3], and g(6)>0 iff H>=29.
usage: python3 -I fresh_lemma.py"""
from fractions import Fraction as F
from sympy import isprime, divisor_sigma as sg
def g(H,d): return d*(H-d-5)**2-(2*H-d)*(2*H-2*d-9)
# 1. g(6)>0 exactly for H>=29 (H<1e6), and monotonicity sample
bad=[H for H in range(12,10**6) if g(H,6)<=0]
print("g(H,6)<=0 exactly for H in [%d,%d], none above"%(min(bad),max(bad)))
for H in (29,105,1155,10**4,10**6):
    ds=range(6,(H-5)//3+1)
    assert all(g(H,d)<g(H,d+1) for d in ds if d+1<=(H-5)//3)
print("g increasing in d on [6,(H-5)/3] for the sampled H")
# 2. the bound d/H for cores: 1155Q has d/H <= 6/1155, 105Q has d/H <= 18/105, both < 1/3 with room
print("1155: d/H <=",F(6,1155)," 105: d/H <=",F(18,105))
# 3. k-fresh capacity K(H,d)=max k with (1+1/(s-5))^k <= 2H/sigma(H)
def K(H,d):
    s=H-d; r=F(2*H,2*H-d); k=0; x=F(1)
    while x*(1+F(1,s-5))<=r: x*=1+F(1,s-5); k+=1
    return k
for H,d in ((1155,6),(105,18),(1155*389,30),(1155*401,102),(1155*1129,4470)):
    print("H=%d d=%d: up to K=%d fresh prime powers > s-5 keep H deficient (d/2=%d)"%(H,d,K(H,d),d//2))
# 4. brute check: H=1155*q (deficient, q<1152 prime) times two fresh primes just above s-5, exponents 1..3
viol=0; tests=0
for q in [p for p in range(389,1152) if isprime(p)][:40]:
    H=1155*q; S=2304*(q+1); s=S-H
    fr=[p for p in range(s-4,s+400) if isprime(p) and H%p][:6]
    for i in range(len(fr)):
        for j in range(i+1,len(fr)):
            for a in (1,2,3):
                for b in (1,2,3):
                    N=H*fr[i]**a*fr[j]**b; tests+=1
                    if sg(N)>=2*N: viol+=1
print("brute: %d products 1155*q*q1^a*q2^b with q1,q2>s-5: abundant or perfect: %d"%(tests,viol))
# 5. three fresh primes above s-5 for H=1155: smallest triple stays deficient (1151,1153,1163)
N=1155*1151*1153*1163; print("1155*1151*1153*1163: sigma-2N =",sg(N)-2*N)
