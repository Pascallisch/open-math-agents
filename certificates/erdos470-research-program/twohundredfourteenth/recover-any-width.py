"""Exact rational candidate filter from gap tuple, exponent classes and F."""
from fractions import Fraction as Q
from math import comb,isqrt,prod
import argparse,json

def ceiling(x):
    return -(-x.numerator//x.denominator)

def ceil_sqrt(x):
    y=isqrt(x.numerator//x.denominator)
    return y+(y*y<x)

def constants(R,D):
    T=2*R
    k2=2*T*T*(R+1)
    kstar=Q(4*R,D*D)*Q(k2*k2,2*T)+Q(8*4**R*T*T,D)*(2+Q(6*R*T,D))+Q(T*T*D*D,2)
    t0=max(2,D,1+ceil_sqrt(16*kstar/T))
    K=Q(T*T,D)*(R*2**R+D)
    cfloor=max(t0+1,ceiling(Q(2*T,D))+2,1+ceil_sqrt(64*K/T),32*R**3)
    return T,t0,K,cfloor

def problem(D,F,gaps,classes):
    R=len(gaps)
    assert R>=3 and 0<D<2*R and F>0 and len(classes)==R
    assert gaps[0]==0 and all(x<y for x,y in zip(gaps,gaps[1:]))
    assert all(e in (1,2,3) for e in classes)
    T,t0,K,cfloor=constants(R,D)
    V=sum(gaps)
    S=F-D*(classes.count(1)+comb(R,2))
    X=[D*(g-Q(V,R))+Q(S,R) for g in gaps]
    M=max(map(abs,X))
    tmin=max(Q(t0),-min(X)/(T-Q(D,2)))
    return T,X,M,t0,tmin,K,cfloor

def state(t,T,D,X,classes):
    v=[Q(D)/(T*t+x) for x in X]
    L=[sum(u**j for j in range(e+1)) for u,e in zip(v,classes)]
    J=prod(L)
    target=1/(1-Q(D,2)/t)
    return v,L,J,target

def residual(t,T,D,X,classes):
    _,_,J,target=state(t,T,D,X,classes)
    return Q(T*T,D)*t*t*(J-target)

def rounded(t):
    return (2*t.numerator+t.denominator)//(2*t.denominator)

def bracket_round(aa,tmin):
    f=aa(tmin)
    if f==0:return (None if tmin.denominator==2 else rounded(tmin)),'left zero'
    if f<0:return None,'no zero on certified half-line'
    l=tmin; r=2*l
    while aa(r)>0:
        l=r; r*=2
    while True:
        a,b=rounded(l),rounded(r)
        if a==b:return a,'one rounding cell'
        if b==a+1:
            s=aa(Q(2*a+1,2))
            if s==0:return None,'zero exactly at half-integer'
            return (b if s>0 else a),'one exact half-integer comparison'
        m=(l+r)/2; v=aa(m)
        if v==0:
            return (None if m.denominator==2 else rounded(m)),'exact zero'
        if v>0:l=m
        else:r=m

def recover(D,F,gaps,classes):
    T,X,M,t0,tmin,K,cfloor=problem(D,F,gaps,classes)
    if M<T*t0 or M*M<=256*T*K:
        return {'status':'outside certified offset range','M':str(M),'core_floor':cfloor}
    a=lambda t:residual(t,T,D,X,classes)
    C,why=bracket_round(a,tmin)
    out={'status':why,'M':str(M),'core_floor':cfloor,'candidate':C}
    if C is None:return out
    if C<cfloor:
        out['status']='no sufficiently large candidate in the certified range'
        return out
    if C%2==0:
        out['status']='candidate excluded because core is not odd'
        return out
    if D%2 and isqrt(C)**2!=C:
        out['status']='candidate excluded because core must be square'
        return out
    bases=[(T*C+x)/D for x in X]
    out['bases']=[str(p) for p in bases]
    if any(p.denominator!=1 or p<=C for p in bases):
        out['status']='candidate excluded by exterior base integrality or ordering'
        return out
    out['status']='one proposed candidate for exact divisor-sum and prime tests'
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('D',type=int)
    p.add_argument('F',type=int)
    p.add_argument('gaps',help='comma-separated increasing gaps starting at 0')
    p.add_argument('classes',help='comma-separated classes 1,2,3 (3 for ≥3)')
    a=p.parse_args()
    print(json.dumps(recover(a.D,a.F,list(map(int,a.gaps.split(','))),list(map(int,a.classes.split(',')))),indent=2))
