from math import gcd,isqrt,prod
from pathlib import Path

def trial(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def certify(n,qs):
    assert all(trial(p) and (n-1)%p==0 for p in qs)
    F=prod(qs)
    assert (n-1)%F==0 and F>isqrt(n)
    assert pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//p,n)-1,n)==1 for p in qs)

small=[(3,2),(5,1),(7,1),(317,4),(631,1),(1319,2),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(163417,1),(17751121,1)]
large=[(10000000000000079,2,(955193,15814333)),(100000000000000019,2,(22237301,2248474309)),(1000000000000000079,2,(20658596041813,)),(359683477262617,1,(2081,2440439))]
assert all(trial(p) for p,e in small)
for p,e,qs in large:certify(p,qs)
factors=small+[(p,e) for p,e,qs in large]
assert len({p for p,e in factors})==len(factors)
N=prod(p**e for p,e in factors)
sigma=prod(sum(p**j for j in range(e+1)) for p,e in factors)
E=sigma-2*N
D=[int(x) for x in Path(__file__).with_name('terra-three-square-semiperfect-divisors.txt').read_text().split()]
assert E>942 and len(D)==328 and len(set(D))==328
assert all(0<z<N and N%z==0 for z in D)
assert sum(D)==E
Q=N//315;sigQ=sigma//624
assert N==315*Q and sigma==624*sigQ
assert gcd(Q,sigQ)==gcd(sigQ,105*157)==1
F=104*sigQ-105*Q-157
assert E==942+6*F and F>0
print('N=',N)
print('sigma_N=',sigma)
print('actual_excess=',E)
print('candidate_Q_rank=',len(factors)-3,'divisors=',len(D),'distinct=True all_proper=True exact_sum=True')
print('gcd_Q_sigmaQ=1 gcd_sigmaQ_105157=1 F_positive=True')
print('Result: subtracting these distinct proper divisors from the full proper-divisor sum represents N; semiperfect=True.')
