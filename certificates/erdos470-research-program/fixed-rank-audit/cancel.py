# Cancellation check for the limit product.
# Limit of I along a stabilized subsequence = prod_{divergent fixed primes r} r/(r-1) * prod_{fixed powers q^a} I(q^a) * 1 (escaping).
# Claim: if D = set of divergent primes is nonempty, the largest P in D divides the reduced numerator of the limit, so limit != 2.
from fractions import Fraction
from itertools import combinations, product
def primes(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]
def vp(n,p):
    v=0
    while n%p==0: n//=p; v+=1
    return v
OP=[p for p in primes(60) if p>2]
res={'configs':0,'with_divergent':0,'P_in_denominator':0,'limit_eq_2_with_divergent':0,'no_divergent_limit_eq_2':0}
examples=[]
perfect_limits=[]
# choose up to 3 divergent primes, up to 3 fixed prime powers with distinct bases, total distinct bases <= 6
for nd in range(0,3):
  for D in combinations(OP[:12],nd):
    for nf in range(0,4):
      for F in combinations([p for p in OP if p not in D],nf):
        for exps in product(range(1,7),repeat=nf):
          L=Fraction(1)
          for r in D: L*=Fraction(r,r-1)
          for q,a in zip(F,exps):
            L*=Fraction(q**(a+1)-1, q**a*(q-1))
          res['configs']+=1
          if D:
            res['with_divergent']+=1
            P=max(D)
            if vp(L.numerator,P)==0 or vp(L.denominator,P)>0:
                res['P_in_denominator']+=1; examples.append((D,F,exps,L))
            if L==2: res['limit_eq_2_with_divergent']+=1
          else:
            if L==2:
                res['no_divergent_limit_eq_2']+=1; perfect_limits.append((F,exps))
print(res)
print('counterexamples to survival of P:',examples[:5])
print('limits equal to 2 with no divergent exponent (stabilized perfect cores):',perfect_limits)
