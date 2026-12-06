"""Exact symbolic branch implications checked on integral true product equations."""
from itertools import product,combinations
from math import prod
from collections import Counter
def v2(x):
    return (x&-x).bit_length()-1
counts=Counter()
for primes in combinations([3,5,7,11,13,17],3):
    for exps in product(range(1,7),repeat=3):
        R=prod(p**e for p,e in zip(primes,exps))
        S=prod(sum(p**i for i in range(e+1)) for p,e in zip(primes,exps))
        K=sum(v2(e+1) for e in exps)
        extra=sum(v2(p+1)-1 for p,e in zip(primes,exps) if e%2)
        assert v2(S)==K+extra
        for t,s in [(1,1),(3,4),(7,32),(11,6),(15,64)]:
            a=t*R-s*S
            if not a%2:continue
            assert (t*R-a)%(s<<K)==0
            if not K:
                assert R%8==1 and (t*R-a-s)%(s<<1)==0
                counts['all even']+=1
            elif v2(s)+K>=2:
                residue=a*pow(t,-1,4)%4
                assert R%4==residue
                if residue==3:
                    assert (t*R-a)%(s<<(K+1))==0
                    counts['3 modulo 4']+=1
                else:
                    assert (t*R-a-(s<<K))%(s<<(K+1))==0 or (t*R-a)%(s<<(K+2))==0
                    counts['1 modulo 4']+=1
assert all(counts[k] for k in ('all even','3 modulo 4','1 modulo 4'))
print('Exact signed-equation gate controls',dict(counts))
