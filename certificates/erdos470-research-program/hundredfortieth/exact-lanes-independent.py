"""Director's separate integer replay. No dependency on the lead scripts."""
from math import gcd, isqrt, prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

# Team Existence: inverse product argument, rather than scan quotient (1).
H=(47,59,71,83,89,101,113,131,167,173,197,227,239,251,257,269,311)
assert len(set(H))==17 and all(p>42 and prime(p) for p in H)
T=prod(H)**2
ST, rem=divmod(prod(p**3-1 for p in H),prod(p-1 for p in H))
assert rem==0 and gcd(T,ST)==gcd(ST,105)==1 and ST%3==1
S=13*ST; d=15*T-S
assert d>0
F=S*(S+d)-7*d
start=max(S//d+1,43); stop=(isqrt(F-1)+S)//d
assert (start,stop)==(12470,24938)
assert sum(F%(d*q-S)==0 for q in range(start, stop+1))==0
print(f'E42 product F: {stop-start+1} lattice points with 0 positive divisor matches')

# Team Nonexistence: exact arithmetic for both controls.
xs=(313,521,937,1249,2081,2393,3121,3329,3433,4057,4889,4993,6449)
B=prod(xs); U=prod(p+1 for p in xs)
assert all(p>42 and prime(p) and p%104==1 for p in xs)
assert gcd(B,U)==gcd(B,624)==1 and 104*U>105*B
assert 624*U-630*B==291054589604557329505932500813629220895930
assert (-7*pow(105,-1,104))%104==97!=B%104
N=315*97
sigma=lambda n: sum(d+(n//d if d*d<n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
assert N==30555 and sigma(N)-2*N==42 and gcd(sigma(N),97)==1
assert all(N%d==0 for d in (1,5,15,21)) and sum((1,5,15,21))==42
assert [2*(N//p)-sigma(N//p) for p in (3,5,7,97)]==[1554,2030,1086,6]
print('Seam controls: exact represented E=42 and abundant clean output at a wrong residue')
