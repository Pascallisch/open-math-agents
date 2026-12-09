"""INDEPENDENT verifier for scan.json (pure Python; does not import scan/localsolv). Core data re-typed.
For every claimed obstruction (b,pair)->m: over all units q,R mod m, 2A q^a R^c - s*σ(q^a)σ(R^c) ≢ 6 (mod m), σ as an explicit power sum.
Also: (i) the claimed open set + obstructed set == the input open list for b; (ii) Lemma G list: b with a prime p>=5 dividing gcd(A,σ(A))
(then every pair is impossible: σ(P)≡0, 2P-6≡-6 mod p); (iii) exact big-int F mod m on random 62-bit primes (every 25th claim)."""
import json, random
from math import gcd
import sympy
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
X=88494327859513
def S(p,e): return sum(p**i for i in range(e+1))
d=json.load(open('scan.json')); J=json.load(open('../kdiv/open_after_J_b1_10.json')); U=json.load(open('../kdiv/open_after_U.json'))
random.seed(7); PR=[sympy.nextprime(random.getrandbits(62)) for _ in range(12)]
bad=0; nclaims=0; lemG=[]
for b in range(1,41):
    A=X**b; s=S(X,b)
    for p,e in V: A*=p**e; s*=S(p,e)
    inp={tuple(x) for x in (J[str(b)] if str(b) in J else U[str(b)])}
    got={tuple(x) for x in d[str(b)]['open']}|{tuple(int(t) for t in k.strip('()').split(',')) for k in d[str(b)]['obs']}
    if inp!=got: print('SET MISMATCH b',b); bad+=1
    if any(s%p==0 for p in [5,7]+[p for p,_ in V[3:]]+[X]): lemG.append(b)
    for k,(path,m) in d[str(b)]['obs'].items():
        a,c=(int(t) for t in k.strip('()').split(','))
        nclaims+=1
        Us=[t for t in range(m) if gcd(t,m)==1]
        Sa={q:sum(pow(q,i,m) for i in range(a+1)) for q in Us}; Sc={R:sum(pow(R,i,m) for i in range(c+1)) for R in Us}
        if any((2*A*pow(q,a,m)*pow(R,c,m)-s*Sa[q]*Sc[R]-6)%m==0 for q in Us for R in Us): print('FAIL',b,k,m); bad+=1
        if nclaims%25==0:
            if any((2*A*q**a*R**c-s*S(q,a)*S(R,c)-6)%m==0 for q in PR for R in PR if q!=R): print('BIGINT FAIL',b,k); bad+=1
print('claims verified:',nclaims,'failures:',bad)
print('Lemma G b (prime>=5 | gcd(A,σ(A))):',lemG)
print('open per b:',{b:len(d[str(b)]['open']) for b in range(1,41)},'TOTAL OPEN',sum(len(d[str(b)]['open']) for b in range(1,41)))
