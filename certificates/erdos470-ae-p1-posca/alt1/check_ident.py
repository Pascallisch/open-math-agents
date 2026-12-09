import random
from alt1 import S,E,roots_c
from gmpy2 import mpz
random.seed(30)
for _ in range(3000):
    A=random.randint(1,10**9); s=random.randint(1,2*A-1); D=2*A-s
    p,r=random.randint(2,10**4),random.randint(2,10**4); a,c=random.randint(1,6),random.randint(1,6)
    d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
    assert E(D,s,p,a)*E(D,s,r,c) == d*D + 2*A*s*S(p,a-1)*S(r,c-1)
print('identity (I) exact on 3000 random (A,s,p,r,a,c), general d')
# planted: generic d recovered by the root/cutoff solver
random.seed(31); n=0; found=0
for _ in range(300):
    A=mpz(random.randint(10**6,10**9)); s=A+random.randint(1,A-1); D=2*A-s
    p,r=mpz(random.choice([101,103,107,109,113])),mpz(random.choice([127,131,137,139,149]))
    a,c=random.randint(2,4),random.randint(2,5)
    d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
    if d<=0: continue
    n+=1; h,_,_=roots_c(A,s,D,p,a,d=d)
    found+= any(x['r']==r and x['c']==c for x in h)
print('planted generic-d controls:',found,'/',n)
