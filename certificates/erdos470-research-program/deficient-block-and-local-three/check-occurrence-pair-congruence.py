#!/usr/bin/env python3
from itertools import combinations
from math import gcd,isqrt
from functools import reduce

def sigma(n):
 return sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
def check(n,occ,tau):
 G=reduce(gcd,((p-1)*(q-1) for p,q in combinations(occ,2)))
 E=sigma(n)-2*n
 v=(tau//2-2)*(n+1)-(E-2)
 assert isqrt(n)**2!=n and v%G==0
 return G,E,v
assert check(3465,[3,3,5,7,11],24)==(4,558,34104)
G,E,v=check(45,[3,3,5],6)
assert (G,E,v)==(4,-12,60)
wrong=(3-1)*(5-1)
assert wrong==8 and v%wrong!=0
print('positive-excess control 3465: G=4, E=558, expression=34104')
print('repeated-occurrence control 45: G=4, E=-12, expression=60; wrong distinct-base gcd=8')
