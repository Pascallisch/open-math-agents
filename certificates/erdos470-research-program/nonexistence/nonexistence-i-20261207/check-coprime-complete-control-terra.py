from itertools import product
from math import gcd, isqrt, prod

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def sigpow(p,a):
    return sum(p**j for j in range(a+1))

blocks=[(3,2),(7,2),(11,2),(13,2)]
K=prod(p**a for p,a in blocks)
core_sigma=prod(sigpow(p,a) for p,a in blocks)
D=2*K-core_sigma
S=core_sigma//D
p,q=44029,44041
assert all(prime(r) for r,a in blocks) and prime(p) and prime(q)
assert (K,D,S)==(9018009,819,22021) and K%D==core_sigma%D==0
T=p*q; N=K*T; sigN=core_sigma*(p+1)*(q+1); E=sigN-2*N
e=E//D
assert (N,E,e)==(17486651614132701,270517338,330302)
assert E%D==0 and S<e<p*S and gcd(T,e)==gcd(T,E)==1
for r,a in blocks+[(p,1),(q,1)]:
    original=sigpow(r,a)
    assert sigN%original==0 and N%r==0
    assert 2*(N//r)>(sigN//original)*sigpow(r,a-1)

core_divisors=sorted(prod(p**a for (p,_),a in zip(blocks,exps))
                     for exps in product(*(range(a+1) for _,a in blocks)))
assert len(core_divisors)==81 and sum(core_divisors)==core_sigma
bits=1
for d in core_divisors: bits |= bits<<d
bitmap=bits.to_bytes((core_sigma+8)//8,'little')
assert all(bitmap[(D*j)//8]>>(D*j%8)&1 for j in range(S+1))
assert all(d in core_divisors for d in (5733,3003,1911))
assert E==q*5733+core_sigma-3003-1911
assert gcd(N,E)==5733
print('six strict deletions, all 22022 normalized digits, exact E, tail gcd and literal semiperfection passed')
