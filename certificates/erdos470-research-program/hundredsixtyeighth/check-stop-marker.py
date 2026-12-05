"""Exact small controls for both orientations and any ordering at a tie."""
from fractions import Fraction as F
from math import gcd,prod

def factor(n):
    p=3;fs=[]
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:fs.append((p,e))
        p+=2
    if n>1:fs.append((n,1))
    return fs

checks=nodes=ties=0; neg=pos=before=after=0
for n in range(3,10000,2):
    f=factor(n)
    sig=prod(sum(p**j for j in range(e+1)) for p,e in f)
    A=prod(F(p,p-1) for p,e in f)
    for u,v in [(3,2),(5,4),(7,4)]:
        if gcd(u,n)>1:continue
        d=v*sig-u*n
        assert d
        Y=F(n,abs(d))
        if Y<1:before+=1;continue
        checks+=1
        if d>0:pos+=1
        else:neg+=1
        C=1+v*A*(len(f)+sum(F(p,p-1) for p,e in f))
        heights=[(p,0,F(p,p-1)) for p,e in f]+[(p**(e+1),1,1-F(1,p**(e+1))) for p,e in f]
        for tie in (-1,1):
            events=sorted(heights+[(Y,2,None)],key=lambda t:(t[0],t[1]*tie))
            Fheight=1;J=F(1)
            for h,kind,val in events:
                assert abs(J-F(u,v))>=F(1,v*Fheight)
                assert h<=C*Fheight
                if kind==2:
                    if any(Y==t[0] for t in heights):ties+=1
                    if not any(Y<t[0] for t in heights):after+=1
                    break
                J*=val;Fheight*=h;nodes+=1
print('Exact marker controls',checks,'positive',pos,'negative',neg,'trivial',before,
      'prime events',nodes,'tie controls',ties,'after all primes',after)
