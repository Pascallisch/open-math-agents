# Perfect-core family algebra, checked on the even perfect cores d=6,28,496 (the only concrete perfect cores available;
# no odd perfect number is known, so the odd families themselves cannot be instantiated).
# Claims: for perfect d and prime p not dividing d: E(d*p) = 2d; d*p is semiperfect via {p*delta : delta|d, delta<d};
# for exponent a>=2: E(d*p^a) = 2d*(p^a-1)/(p-1) >= 2d*p^{a-1} >= 2 N / p.
from common import divisors
def sigma(n): return sum(divisors(n))
out=[]
for d in [6,28,496]:
    assert sigma(d)==2*d
    for p in [3,5,7,11,13,17,19,23,31,37,101]:
        if d%p==0: continue
        N=d*p
        E=sigma(N)-2*N
        wit=[p*dl for dl in divisors(d) if dl<d]
        ok = E==2*d and sum(wit)==N and len(set(wit))==len(wit) and all(N%w==0 and w<N for w in wit)
        out.append((d,p,1,N,E,ok))
        for a in [2,3]:
            N=d*p**a
            E=sigma(N)-2*N
            ok = E==2*d*(p**a-1)//(p-1) and E>=2*N//p and 2*N%p==0
            out.append((d,p,a,N,E,ok))
bad=[o for o in out if not o[5]]
print('family checks',len(out),'failures',bad)
for o in out[:6]: print(o)
# General bound used in pruning: if p | X then sigma(X)-X >= X/p, equality iff X prime.
viol=0; eq=0
for X in range(2,20000):
    s=sum(divisors(X))-X
    for p in divisors(X):
        if p>1 and all(p%q for q in range(2,int(p**.5)+1)):
            if s*p < X: viol+=1
            if s*p==X: eq+= (X==p)
print('sigma(X)-X >= X/p violations',viol)
