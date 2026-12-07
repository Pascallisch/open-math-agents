from math import prod, gcd
blocks = [(3, 4), (7,1), (19,1), (31,1), (43,1), (67,1), (73,1), (79,1), (103,1), (109,1)]
def sig(p,e): return sum(p**i for i in range(e+1))
N=prod(p**e for p,e in blocks)
sigma=prod(sig(p,e) for p,e in blocks)
E=sigma-2*N
A=109*79*67*43*7
B=103*3**4*73*31*19
assert N==62295300628704927 and E==944348085822146
assert A*B==N and gcd(A,B)==1
sa=prod(sig(p,e) for p,e in blocks if A%p==0)
sb=prod(sig(p,e) for p,e in blocks if B%p==0)
ta=prod(e+1 for p,e in blocks if A%p==0)
tb=prod(e+1 for p,e in blocks if B%p==0)
assert (sa,sb,ta,tb)==(210636800,595978240,32,80)
assert sa+sb<E
for p,e in blocks:
 deficit=2*(N//p)-(sigma//sig(p,e))*sig(p,e-1)
 assert deficit>0 and (e+1)**2<=ta*tb
 print('p',p,'maximal-deletion deficiency',deficit)
print('sigma(A)+sigma(B)',sa+sb,'< E',E,'tau(A),tau(B)',ta,tb)
