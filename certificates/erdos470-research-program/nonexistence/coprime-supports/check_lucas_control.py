"""A primitive abundant squarefree Lucas–Carmichael control, including an excess representation."""
from math import gcd, isqrt, lcm, prod

primes = (5,7,11,17,23,31,37,47,53,71,103,107,113,127,151,173,191,227,233,311,383,463,521,607,863,911,1151,1823,2087,2963,4523,5927,20357,27143,29753)
omitted = (
    682970375835899431501957487552506558935170136987210024136912004193082179325284641,
    641452732895268506439762160936256823662064313167683011329056497846380364506523,
    37123627205474323773167403393794632441419370455151030544308077764469699053,
    101373374165017481184844211478789210646746365103748713036929758374949,
    10068124943680517102464257970218276089881762797931332149869441,
    65636690168635448534023967480488227102899005820259583,
    43839535339180958330497118731638798417566929,
    93121133875054867403684799336985607,
    16081189278261945532851695, 76679504609100293, 63537281231, 471121,
    115, 113, 107, 103, 85, 77, 71, 55, 53, 47, 37, 35, 31, 23, 11, 5,
)
assert len(set(primes)) == 35
assert all(all(p % j for j in range(2, isqrt(p)+1)) for p in primes)
n = prod(primes)
sigma = prod(p+1 for p in primes)
L = lcm(*(p+1 for p in primes))
assert L == 24755328 and (n+1) % L == 0
assert all((n//p-1) % (p+1) == 0 for p in primes)
assert gcd(n,sigma) == 1 and 2*n < sigma and sigma*max(primes) < 2*n*(1+max(primes))
assert len(set(omitted)) == len(omitted) and sum(omitted) == sigma-2*n
assert all(0 < d < n and n%d == 0 for d in omitted)
print('N', n, 'E', sigma-2*n)
print('rank',len(primes),'max',max(primes),'lcm',L,'index',sigma/n)
print('omitted proper divisors',len(omitted),'unmatched part of sigma/2',(sigma//2)//gcd(n+1,sigma//2))
