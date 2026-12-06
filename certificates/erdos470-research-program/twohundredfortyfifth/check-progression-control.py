from math import gcd, isqrt, prod

m, e = 1008, 6
ps = 13,97
assert all(p%21==13 for p in ps)
h, s = prod(ps), prod(p+1 for p in ps)
delta = 2*h-s
assert gcd(h,s)==1 and delta>0
c = (s-e)//2 * pow(delta//2,-1,m) % m
t = (1-c)*pow(m,-1,h)%h
q=4_584_997
assert q%(m*h)==c+m*t and all(q%i for i in range(2,isqrt(q)+1))
N, sigma = h*q, s*(q+1)
assert q>s and gcd(N,sigma)==1 and (sigma-2*N-e)%(2*m)==0
assert sigma <2*N
print(f'H={h}; sigma(H)={s}; q={q}; gcd={gcd(N,sigma)}; actual excess={sigma-2*N}; its residue mod {2*m} is {e}; extension is deficient')
