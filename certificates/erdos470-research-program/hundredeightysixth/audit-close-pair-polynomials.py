"""Two independent finite-field degree certificates for the close-pair inverse."""
from math import comb
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_gcdex,gf_mul,gf_pow_mod,gf_rem

def std(e,t,p):
    n=e+1
    f=[(comb(n,j)*pow(t,n-j,p))%p for j in range(n,-1,-1)]
    f[0]=(f[0]+1)%p;f[-1]=(f[-1]-1)%p
    l=gf_pow_mod([1,t,0],e,f,p,ZZ);s,_,g=gf_gcdex(l,f,p,ZZ)
    assert g==[1]
    a=gf_rem(gf_mul(s,[-1%p,(2-t)%p,(t-1)%p],p,ZZ),f,p,ZZ)
    return tuple(a[::-1])

def direct(e,t,p):
    n=e+1; f=[comb(n,j)*pow(t,n-j,p)%p for j in range(n+1)]
    f[0]=(f[0]-1)%p;f[-1]=(f[-1]+1)%p
    def trim(a):
        while len(a)>1 and a[-1]==0:a.pop()
        return a
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for j,u in enumerate(a):
            if u:
                for k,v in enumerate(b):c[j+k]+=u*v
        if len(c)>n:
            inv=pow(f[-1],-1,p)
            for j in range(len(c)-1,n-1,-1):
                z=c[j]*inv%p
                if z:
                    for k,v in enumerate(f[:-1]):c[j-n+k]-=z*v
            c=c[:n]
        return trim([x%p for x in c])
    m0=f[0]; mt=sum(v*pow(-t,i,p) for i,v in enumerate(f))%p
    a=[-v*pow(m0,-1,p)%p for v in f[1:]]
    quot=[0]*n;quot[-1]=f[-1]
    for j in range(n-2,-1,-1):quot[j]=(f[j+1]-t*quot[j+1])%p
    b=[-v*pow(mt,-1,p)%p for v in quot]
    assert mul(a,[0,1])==[1] and mul(b,[t,1])==[1]
    l=mul(a,b);r=[1]; k=e
    while k:
        if k&1:r=mul(r,l)
        k>>=1
        if k:l=mul(l,l)
    return tuple(mul(r,[t-1,2-t,-1]))

for p,t in ((5,0),(5,2),(5,3),(7,2),(7,3),(7,4),(7,5)):
    a=std(312,t,p); b=direct(312,t,p)
    assert a==b and len(a)-1==(312 if t else 4)
    print('prime',p,'gap residue',t,'degree',len(a)-1,'leading coefficient',a[-1])
