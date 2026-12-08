"""Exact checks of AE-P29 reductions on random data (no solution assumed) and a toy planted core."""
import random
random.seed(29)
for _ in range(3000):
    s=random.randint(10,10**12); D=random.randint(1,10**8); A2=s+D   # A2 = 2A
    p,r=random.randint(2,10**7),random.randint(2,10**7)
    u,v=D*p-s,D*r-s
    W=D*p*r-s*(p+r+1)
    assert u*v==s*(s+D)+D*W                                  # uv = 2As + D*W   (2A=s+D)
    Kp=A2*s*p*(p+1)+6*u                                       # K'(p)=2A s p(p+1)+6(Dp-s)
    Num=s*(p+1)*(r+1)+6
    assert (u*Num - (s*(p+1)*(s*(p+1)+u)+6*u)) % W == 0 if W else True   # u*Num == K'(p) mod W
    assert s*(p+1)*(s*(p+1)+u)+6*u == Kp
    Psi=A2*A2*s*s*r*(r+1)+6*A2*s*v                            # Psi(r)=4A^2 s^2 r(r+1)+12 A s (Dr-s)
    assert (v*v*Kp - Psi) % W == 0 if W else True
# toy: smallest odd d=6 core with three singletons over a kernel: 1155 = 3*5*7*11 -> A=3 (s=4,D=2), p,r,q=5,7,11
s,D=4,2; p,r,q=5,7,11
assert D*p*r*q - s*(p*r+p*q+r*q+p+r+q+1)==6
W=D*p*r-s*(p+r+1); assert (s*(p+1)*(r+1)+6)%W==0 and (s*(p+1)*(r+1)+6)//W==q
print("P29 identities exact; toy 1155=3*5*7*11: W=",W,"q=",q)
