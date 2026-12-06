# Independent slice replay of the cited Goormaghtigh theorem in the shape used here:
# no value <=10^60 equals R_m(p)=R_m'(p') for distinct odd primes p,p'<10^5 and primes m,m'>=7.
from sympy import primerange
R = lambda p, m: (p**m - 1)//(p - 1)
LIM = 10**60; seen = {}; coll = []; cnt = 0
ms = list(primerange(7, 200))
for p in primerange(3, 10**5):
    for m in ms:
        v = R(p, m)
        if v > LIM: break
        cnt += 1
        if v in seen: coll.append((v, seen[v], (p, m)))
        else: seen[v] = (p, m)
print('values tested', cnt, 'collisions', coll)
