"""Independent integer replay of Dot's weighted conditional-collision bound."""
from itertools import combinations
from math import factorial, prod


primes=(3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113)
N=deeper=0
for i in range(len(primes)-2):
    for n in range(2,min(16,len(primes)-i)+1):
        p=primes[i:i+n]; den=prod(p); weights=[den//r for r in p]
        W=sum(weights); m=max(weights)
        # Enumerate subsets directly, independently of the reporter's coefficient recurrence.
        for j in range(1,n+1):
            if (j-1)*m>=W:break
            coefficient=sum(prod(c) for c in combinations(weights,j))
            bound=prod(W-k*m for k in range(j))
            assert factorial(j)*coefficient>=bound>0
            N+=1
            if j*(j-1)*m>=2*W:deeper+=1
assert (N,deeper)==(1760,771)
print(f'{N} exact positive conditional-collision cases; {deeper} have nonpositive union bound')
