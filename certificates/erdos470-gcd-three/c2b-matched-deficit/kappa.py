# For an odd seed C: G=gcd(2C,sigma(C)), the excluded primes Pi = primes of sigma(C)/G that divide 2C,
# and kappa = least integer >1 coprime to Pi. For any odd unitary multiple M=C*V, D(M)/G is an integer
# coprime to every prime in Pi (D/G = (2C/G)V - (sigma(C)/G)sigma(V) == (2C/G)V mod each such prime).
import sys
from math import gcd
from sympy import divisor_sigma, factorint, primerange
def info(C):
    S=int(divisor_sigma(C)); G=gcd(2*C,S); R=S//G
    Pi=sorted(l for l in factorint(R) if (2*C)%l==0)
    k=2
    while any(k%l==0 for l in Pi): k+=1
    return S,G,R,Pi,k
for C in map(int,sys.argv[1:]):
    S,G,R,Pi,k=info(C)
    print(f"C={C} sigma={S} G={G} sigma/G={R}={factorint(R)} excluded primes={Pi} kappa={k} max remaining blocks forcing k=1: {(k-1)//2}")
# brute-force check of the coprimality claim on random small unitary multiples of 105 and 906465
import random
from sympy import isprime
for C in (105,906465):
    S,G,R,Pi,k=info(C); bad=0
    for _ in range(3000):
        V=1
        for _ in range(random.randint(1,3)):
            p=random.choice([p for p in primerange(11,400) if C%p and V%p])
            V*=p**random.randint(1,3)
        M=C*V; D=2*M-int(divisor_sigma(M))
        if D%G or any((D//G)%l==0 for l in Pi): bad+=1
    print("check",C,"random multiples violating claim:",bad)
