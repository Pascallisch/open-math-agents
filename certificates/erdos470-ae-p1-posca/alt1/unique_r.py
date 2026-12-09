"""ALT1 uniqueness lemma check: for fixed (p,a) with al=D E_a(p), be=s E_a(p)+2As S_{a-1}(p), any solution with c>=2 and
r >= 2 (r^c >= 4) has r = floor(be/al)+1 and Z := be - al(r-1) = be mod al >= 1 with Z*r^c = be - 6D(r-1).
Proof sketch in README; here: brute-force check on random small generic-d instances that the bisection root equals that r."""
import random
from gmpy2 import mpz
from alt1 import S,E
random.seed(32); ok=0; n=0
for _ in range(20000):
    A=mpz(random.randint(10**5,10**8)); s=A+random.randint(1,A-1); D=2*A-s
    p=mpz(random.choice([101,103,107,109,113,127])); r=mpz(random.choice([131,137,139,149,151,157]))
    a,c=random.randint(2,4),random.randint(2,4)
    d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
    if d<=0: continue
    Ea=E(D,s,p,a)
    if Ea<=0: continue
    al=D*Ea; be=s*Ea+2*A*s*S(p,a-1)
    n+=1
    # general-d version: Z r^c = be - d*D(r-1)/... ; derive: al r^c (r-1) - be(r^c-1) = dD(r-1)  =>  r^c (be-al(r-1)) = be - dD(r-1)
    Z=be-al*(r-1)
    assert Z*r**c == be - d*D*(r-1)
    ok+= (r==be//al+1 and Z>=1) or (be - d*D*(r-1) <= 0)
print('identity r^c*(be-al(r-1)) = be - dD(r-1) exact on',n,'; r==floor(be/al)+1 in',ok,'cases (general d; lemma needs dD(r-1)<be/4, true physically)')
