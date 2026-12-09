"""Independent verifier (pure Python, no numpy, no localsolv import). For each claimed (pair, m): over ALL q,R mod m with gcd(qR,m)=1
(q,R are primes > 2^56, so they are units mod every m tested), check 2A q^a R^c - s*sigma(q^a)*sigma(R^c) != 6 mod m.
sigma computed as explicit sum of powers mod m. Non-degeneracy control: some other d mod m IS attained (equation genuinely solvable for that constant).
Also a direct sample: 200 random actual prime pairs of ~60 bits, exact big-int F mod m != 0."""
import random, sympy
from math import gcd
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
x=88494327859513
A=x; s=1+x
for p,e in V: A*=p**e; s*=sum(p**i for i in range(e+1))
def sg(q,e,m): return sum(pow(q,i,m) for i in range(e+1))%m
claims={(2,2):[8,17],(2,4):[8,17],(4,2):[8,17],(6,2):[8,17],(2,5):[9],(5,2):[9],(3,3):[5,13],(3,4):[5],(3,5):[7,9]}
random.seed(1)
P=[sympy.nextprime(random.getrandbits(60)) for _ in range(40)]
for (a,c),ms in claims.items():
  for m in ms:
    U=[t for t in range(m) if gcd(t,m)==1]
    vals={(2*A*pow(q,a,m)*pow(R,c,m)-s*sg(q,a,m)*sg(R,c,m))%m for q in U for R in U}
    obs=(6%m) not in vals
    samp=all((2*A*q**a*R**c - s*sum(q**i for i in range(a+1))*sum(R**i for i in range(c+1)) - 6)%m!=0 for q in P for R in P if q!=R)
    print((a,c),'m=',m,'OBSTRUCTED' if obs else 'NOT obstructed','| attained d:',sorted(vals),'| bigint sample ok:',samp)
for (a,c) in [(2,3),(3,2)]:
  print((a,c),'sample mod 4 constraint (q^a R^c = 3 mod 4 needed): A%4=',A%4)
