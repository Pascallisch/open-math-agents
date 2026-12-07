"""Compare all proper six-term subsums to the orbit criterion on actual integers."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod

bound = 30000
sigma = [0]*(bound+1)
blocks = [[] for _ in range(bound+1)]
for d in range(1, bound+1):
    for multiple in range(d, bound+1, d):
        sigma[multiple] += d
    if d >= 2 and not blocks[d]:
        for n in range(d, bound+1, d):
            u = d
            while (n//u) % d == 0:
                u *= d
            blocks[n].append((d, u))

num_inputs = num_pairs = num_quartets = collisions = 0
for n in [70, *range(1, bound+1, 2)]:
    E = sigma[n]-2*n
    if E <= 0:
        continue
    num_inputs += 1
    U = Fraction(sigma[n], E)
    bad = set()
    marked = [(p,u) for p,u in blocks[n] if p%2]
    for (p,u),(q,v) in combinations(marked,2):
        num_pairs += 1
        x,y = p*u,q*v
        Lp = E+2*(n//p)-sigma[n//p]
        Lq = E+2*(n//q)-sigma[n//q]
        D = (p-1)*(q-1)
        P,Q,C = p*(q-1)*Lp,q*(p-1)*Lq,E*D
        terms = (x*P,-P,-C*x,-y*Q,Q,C*y)
        assert sum(terms) == 0 and sum(terms[:3]) == 2*D*n
        divisor = gcd(*terms)
        assert D*gcd(2*n,E)%divisor == 0 and divisor%gcd(E,Lp,Lq) == 0
        assert abs(prod(terms)) == (E*Lp*Lq*u*v*(p*q)**2*D**2)**2
        subsum = any(sum(part)==0 for k in (1,2,3) for part in combinations(terms,k))
        tx,ty = 1+U/(x-1),1+U/(y-1)
        assert subsum == bool({x,tx,x+tx} & {y,ty,y+ty})
        if subsum:
            bad.add((p,q))
            collisions += 1
            print('degenerate', n, 'E', E, 'marks', p, q, 'U', U)
            assert E%u == 0 and E%(p*u) != 0 and E%v == 0 and E%(q*v) != 0
    for quartet in combinations([p for p,_ in marked],4):
        num_quartets += 1
        assert not all(pair in bad for pair in combinations(quartet,2))
print('actual inputs',num_inputs,'pairs',num_pairs,'four-sets',num_quartets,'degenerate pairs',collisions)
