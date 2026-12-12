# Counterexamples to weakened forms of the complement criterion, odd primitive abundant N.
# Criterion (proved): N semiperfect <=> E is a sum of DISTINCT proper divisors of N.
# Weakenings tested:
#  R1 allow N itself as a summand (divisors instead of proper divisors): E = sigma(N)-2N < N always? check
#  W1 E itself is a proper divisor
#  W3 E | N
#  W4 E = sigma(d)-d for some divisor d (aliquot of one divisor)
#  W6 repeated summands allowed (multiset) : trivially true? check smallest
#  W7 E is a subset sum of the prime-power proper divisors only
#  W8 greedy: repeatedly subtract largest proper divisor <= remainder from E reaches 0
import sys
from common import *
LIM=int(sys.argv[1])
sig,spf=sieve_sigma(LIM)
def isprime(p): return p>1 and spf[p]==p
res={}
cex={}
n=0
for N in range(3,LIM+1,2):
    if sig[N]<=2*N: continue
    pd=[d for d in divisors(N) if d<N]
    if not all(sig[d]<=2*d for d in pd): continue   # primitive only
    E=sig[N]-2*N
    semi=bool((subset_sums(pd,N)>>N)&1)
    if not semi: continue
    n+=1
    pp=[d for d in pd if len([1 for p in [spf[d]] if d>1]) and (d==1 or all(d % spf[d]**0==0 for _ in [0])) ]
    # prime powers: d = p^a
    def ispp(d):
        if d==1: return False
        p=spf[d]
        while d%p==0: d//=p
        return d==1
    pp=[d for d in pd if ispp(d)]
    # greedy
    r=E; g=sorted(pd,reverse=True)
    for d in g:
        if d<=r: r-=d
    tests={
     'W1_E_is_proper_divisor': E in pd,
     'W3_E_divides_N': N%E==0,
     'W4_E_aliquot_of_one_divisor': any(sig[d]-d==E for d in pd),
     'W7_E_subset_sum_of_prime_power_divisors': bool((subset_sums(pp,E)>>E)&1),
     'W8_greedy_largest_first': r==0,
    }
    for k,v in tests.items():
        if not v:
            res[k]=res.get(k,0)+1
            cex.setdefault(k,(N,E,pd))
print('odd primitive abundant semiperfect N<=',LIM,':',n)
for k in sorted(set(list(res)+['W1_E_is_proper_divisor','W3_E_divides_N','W4_E_aliquot_of_one_divisor','W7_E_subset_sum_of_prime_power_divisors','W8_greedy_largest_first'])):
    print(k,'failures:',res.get(k,0),'smallest counterexample:',cex.get(k))
# also: E < N always? and sums of proper divisors = N+E
print('max E/N over these:', max(Fr for Fr in [0]))
