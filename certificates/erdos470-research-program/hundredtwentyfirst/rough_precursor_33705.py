"""Exact prescribed-class obstruction and one near-deficient prefix."""
from math import prod,gcd
from sympy import isprime,primerange,n_order
W=33705;K=3745
assert W==9*K and {5:1,7:1,107:1}==__import__('sympy').factorint(K)
assert int(n_order(2,K))==int(n_order(3,K))==636
assert pow(2,3,5)==3 and pow(3,2,7)==2 and pow(2,70,107)==3
# Three explicit prime-modulus congruences are equivalent to the product test.
for r in range(61):
 for s in range(61-r):
  cond=(r+3*s)%4==0 and (2*r+s)%6==0 and (r+70*s)%106==0
  assert cond==(pow(2,r,K)*pow(3,s,K)%K==1)
  if r+s<60 and r+s:assert not cond
assert pow(2,24,K)*pow(3,36,K)%K==1
print('first positive compatible singleton/square count: (24,36), total 60')
ps=[33713,33721,33751,33757,33773,33791,33797,33827,33857]
assert all(isprime(p) and p>W and gcd(p,W)==gcd(p+1,K)==1 for p in ps)
assert ps==[int(p) for p in primerange(W+1,33858) if gcd(int(p)+1,K)==1]
V=prod(ps);SV=prod(p+1 for p in ps)
delta=K*V-(K-1)*SV;numerator=K*V+1
assert delta>1 and gcd(SV,K)==gcd(numerator,delta)==1
assert numerator>(ps[-1]+1)*delta
print('rough output-coprime prefix primes:',ps)
print('exact delta:',delta)
print('gcd of terminal numerator and delta:',gcd(numerator,delta))
print('terminal numerator remainder:',numerator%delta)
print('floor of formal terminal prime:',numerator//delta-1)
print('No terminal prime exists for this prefix: the inverse is nonintegral.')
