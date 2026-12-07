from math import prod
from sympy import Symbol, expand, divisor_sigma, divisors, isprime

S,m,d=map(Symbol,('S','m','d'))
u=3*S+m
T=(u-d)*u*(u+d)
e=S*(u-d+1)*(u+1)*(u+d+1)-(S+1)*T
j=2*d*d+1+3*m-6*m*m-9*(m-1)*S+9*m*(m-1)/2
C=m*(m-1)*(m-2)/4
assert expand(e-j*(S+m/2)+C)==0
assert expand(e-9*(1-m)*S**2-(2*d*d+1+3*m-6*m*m)*S-m*d*d+m**3)==0
print('exact AP excess and congruence identities hold')

K,D,S=3003**2,819,22021
p,u,P=65957,66047,66137
assert all(isprime(t) for t in (p,u,P)) and u-p==P-u
assert 2*K-int(divisor_sigma(K))==D and int(divisor_sigma(K))==D*S
core_divisors=list(divisors(K))[:-1]
mask=1
for coin in core_divisors:mask|=mask<<coin
bitmap=mask.to_bytes((mask.bit_length()+7)//8,'little')
assert all(bitmap[(D*j)//8]&(1<<((D*j)%8)) for j in range(K//D))
e=S*(p+1)*(u+1)*(P+1)-(S+1)*p*u*P
mixed=e//(p*P); H=e-mixed*p*P; k,rem=divmod(H,u)
x=k//3; transfer,bare=divmod(rem,P-u)
digits=(bare,x,k-2*x-transfer,x+transfer,mixed)
weights=(1,p,u,P,p*P)
assert sum(i*w for i,w in zip(digits,weights))==e and max(digits)<K//D
# Reconstruct each of the five independent coefficient representations.
cap=D*max(digits); maskcap=(1<<(cap+1))-1
masks=[1]
for coin in core_divisors:masks.append((masks[-1]|masks[-1]<<coin)&maskcap)
coins=[]
for digit,weight in zip(digits,weights):
    target=D*digit
    for coin,previous in zip(reversed(core_divisors),reversed(masks[:-1])):
        if not (previous>>target)&1:
            coins.append(coin*weight);target-=coin
    assert target==0
N=K*p*u*P;E=D*e
assert len(coins)==len(set(coins)) and sum(coins)==E
assert all(N%coin==0 and coin<N for coin in coins)
assert E==int(divisor_sigma(N))-2*N
assert all(2*(N//r)>divisor_sigma(N//r) for r in (3,7,11,13,p,u,P))
print(f'N={N} K={K} D={D} offsets={(p-3*S,u-3*S,P-3*S)} e={e} E={E}')
print(f'AP digits at {weights}: {digits}, physical terms={len(coins)}, all 7 prime deletions deficient')
