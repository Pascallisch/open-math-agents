import random, sympy, time
from math import gcd
from sympy import divisor_sigma
from uvsieve import uv_scan, crt_pairs
random.seed(5); mods=[3,4,5,7,11,13]
while True:
    A=random.randrange(1,3000,2); s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    a,c=(2,3)
    q=int(sympy.nextprime(random.randrange(10**6,10**8))); R=int(sympy.nextprime(random.randrange(q,100*q)))
    if gcd(A*2*3*5*7*11*13,q*R)!=1: continue
    d=2*A*q**a*R**c - s*sum(q**i for i in range(a+1))*sum(R**i for i in range(c+1))
    u=q+R-1; k=2*A*u-D*q*R; M=60060
    print('A',A,'D',D,'k',k,'DM',D*M, 'k/DM', k/(D*M)); break
t=time.time(); Uc,Vc,MM=crt_pairs(A,s,d,a,c,mods); print('classes',len(Uc),'crt %.2fs'%(time.time()-t))
st={}; t=time.time(); h=uv_scan(A,s,D,a,c,d,u-1000,u+(1<<17),min(D*M-1,k+1000),mods,stats=st); print(h,(q,R),st,'%.2fs'%(time.time()-t))
