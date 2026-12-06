"""Literal two-tail sign checks and a small bounded-deficiency example."""
from math import isqrt

def sigma(n):
    return sum(i+(n//i if i*i!=n else 0) for i in range(1,isqrt(n)+1) if n%i==0)
def geom(p,a):
    return (p**(a+1)-1)//(p-1)
def prime(p):
    return p>=3 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))

for H,d,p,a,q,b,E,L0 in ((5,4,3,3,7,3,3390,-2),(325,216,3,3,7,3,924350,2)):
    S=sigma(H)
    P,Q=p**a,q**b
    U,V=geom(p,a-1),geom(q,b-1)
    T=geom(p,a)*geom(q,b)-P*Q
    L=2*H-p*d
    assert L==L0 and d==2*H-S and T==U+(q*U+P)*V
    assert 2*H*P-S*geom(p,a)==d-L*U>0
    assert L*T==d*(q-p*P)*V+d+E
    assert S*geom(p,a)*geom(q,b)==2*H*P*Q+E
    if L<0:
        assert q<(d*p-1)*(p-1)
    print('control at',H,p,a,q,b,'excess',E,'switch',L)

E=6
dmax=32
hits=set()
base_windows=0
for p in (3,5,7,11,13):
    for H in range(1,((p+1)*dmax-1)//2+1,2):
        if H%p==0:
            continue
        S=sigma(H)
        d=2*H-S
        if not 0<d<=dmax:
            continue
        L=2*H-p*d
        assert L
        qcap=(d+E-2) if L>0 else (d*p-1)*(p-1)-1
        for q in range(p+2,qcap+1,2):
            if H%q==0 or not prime(q):
                continue
            D=S*p*q-2*H*(p-1)*(q-1)
            if D<=0:
                continue
            base_windows+=1
            cap=S*(p+q)+E*(p-1)*(q-1)
            for r,s in ((p,q),(q,p)):
                X=r*r
                a=2
                while X<=cap:
                    coeff=D*X-S*s
                    rhs=S*(r*X-1)+E*(p-1)*(q-1)
                    if coeff>0 and rhs%coeff==0:
                        Y=rhs//coeff
                        B=0
                        Z=Y
                        while Z%s==0:
                            Z//=s
                            B+=1
                        if Z==1 and B>=2:
                            f,g=(a,B) if r==p else (B,a)
                            P,Q=p**f,q**g
                            if S*geom(p,f)<2*H*P:
                                assert S*geom(p,f)*geom(q,g)==2*H*P*Q+E
                                hits.add((H,d,p,f,q,g))
                    X*=r
                    a+=1
assert not hits
print('Exact bounded illustration: d≤32, p≤13, viable saturated base windows',base_windows,'hits',len(hits))
