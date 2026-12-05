"""Independent integer arithmetic and elliptic-curve proof check for the mixed control."""
from ast import literal_eval
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path


HERE=Path(__file__).resolve().parent
EXISTENCE=HERE


def prime64(n):
    """Deterministic Miller--Rabin set on the stated 64-bit domain."""
    assert 1<n<2**64
    if n%2==0:
        return n==2
    d=n-1
    e=0
    while d%2==0:
        e+=1
        d//=2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:
            continue
        x=pow(a,d,n)
        if x==1 or x==n-1:
            continue
        for _ in range(e-1):
            x=x*x%n
            if x==n-1:
                break
        else:
            return False
    return True


def add(P,Q,a,n):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    X,Y=Q
    if x==X:
        if (y+Y)%n==0:
            return None
        assert y==Y
        numerator, denominator=3*x*x+a,2*y
    else:
        numerator, denominator=Y-y,X-x
    slope=numerator*pow(denominator,-1,n)%n
    z=(slope*slope-x-X)%n
    return z,(slope*(x-z)-y)%n


def mult(k,P,a,n):
    Q=None
    while k:
        if k%2:
            Q=add(Q,P,a,n)
        k//=2
        if k:
            P=add(P,P,a,n)
    return Q


def certify(n,certificate):
    expected=n
    for p,t,s,a,(x,y) in certificate:
        assert p==expected and s>0 and (p+1-t)%s==0
        q=(p+1-t)//s
        assert q>(isqrt(isqrt(p))+2)**2 and q<p
        x,y=x%p,y%p
        b=(y*y-x**3-a*x)%p
        assert gcd(6*(4*a**3+27*b*b),p)==1
        Q=mult(s,(x,y),a,p)
        assert Q is not None and mult(q,Q,a,p) is None
        expected=q
    assert prime64(expected)


def main():
    record=loads((EXISTENCE/"cofactor-stationary-mixed.json").read_text())
    u,z=record["u"],record["z"]
    p,q=record["p"],record["q"]
    factors=record["z_primes"]
    v=11011
    W0=819*v
    w=v*z*z
    assert prod(factors)==z and len(set(factors))==len(factors) and min(factors)>W0
    for n in factors[:-1]:
        assert prime64(n)
    z_cert=literal_eval((HERE/"stationary-mixed-input-prime.ecpp").read_text())
    certify(factors[-1],z_cert)
    cards = [literal_eval(line) for line in (EXISTENCE/"cofactor-stationary-mixed-primecards.gp.dat").read_text().splitlines()]
    assert [n for n, _ in cards] == [p, q]
    for n,card in cards:
        certify(n,card)
        print("certified terminal prime digits",len(str(n)),"independent elliptic nodes",len(card))
    assert p==2*w+u and z*z%22021==1
    sigma_B=prod(x*x+x+1 for x in factors)
    gamma=819
    g=p-u-1
    D=u*(p+1)+1
    H=g*(p*p+p+1)*(q+1)-(p-u)*p*p*q
    j=p*v-H
    assert 1<=j<=u and u>v and q>p*W0
    c=u+1
    r=c-j
    t=g*p-u*q
    M=u**3*(r+2-v)+(4-v)*u**2+3*u+1
    quotient,rem=divmod(M,D)
    assert rem==0
    h,rem=divmod(quotient-1,u)
    assert rem==0 and h%2==0 and abs(M)<u**4 and p<u**3
    assert h*D==u*u*(r+2-v)+(4-v)*u+2-p
    assert u*t==p+u*(v-2)-2+h
    assert h==0 and p%u==2 and (w-1)%u==0
    assert p>(u**3//(2*u-1))
    discrepancy=2*w-(2*v-1)*sigma_B-1
    actual=(2*W0-gamma)*sigma_B*(p*p+p+1)*(q+1)-2*W0*z*z*p*p*q
    assert discrepancy==record["stationary_discrepancy"]>0
    assert actual==record["true_excess"]==gamma*(H-discrepancy*(p*p+p+1)*(q+1))<0
    print("squared inputs above 3003^2",len(factors),"largest-input certificate nodes",len(z_cert))
    print("actual parameters satisfy h=0, p mod u=2, u|(w−1), and p<u^3; floor(1000p/u^3)",1000*p//u**3)
    print("promised integer outputs, original low gap, and positive formal excess verified")
    print("exact stationarity fails; discrepancy decimal digits",len(str(discrepancy)),"actual integer deficient",actual<0)

def second_division():
    v=11011
    dil=819
    a=5453
    z=349952920235333
    assert prime64(z) and z>dil*v and z%(2*v-1)==1
    m=a*a-a+2-v
    u,rem=divmod(2*v*z*z+a-1,m-1)
    assert rem==0 and u%2
    p=u*m+1-a
    q=u*m*(m-1)+(1-2*a)*m+a-1
    cards=[literal_eval(line) for line in (HERE/"stationary-mixed-second-division.ecpp").read_text().splitlines()]
    assert len(cards)==2
    for value,card in zip((p,q),cards):
        certify(value,card)
    w=v*z*z
    h=a+1
    r=a*(a*a+1-v)
    j=u+1-r
    g=p-u-1
    t=g*p-u*q
    D=u*(p+1)+1
    M=u**3*(r+2-v)+(4-v)*u**2+3*u+1
    assert M==D*(1+u*h) and t==a*(a-1)
    assert p==2*w+u and 1<=j<=u and p**3<=u**5 and q>p*dil*v
    normalized=g*(p*p+p+1)*(q+1)-(p-u)*p*p*q
    assert normalized==p*v-j>0
    delta=(z+1)*(z-2*v)
    assert delta==2*v*z*z-(2*v-1)*(1+z+z*z)-1>0
    actual=dil*((2*v-1)*(1+z+z*z)*(p*p+p+1)*(q+1)-2*w*p*p*q)
    assert actual==dil*(normalized-delta*(p*p+p+1)*(q+1))<0
    print("second-division true prime controls",p,q,"ECPP nodes",[len(c) for c in cards])
    print("h",h,"k",0,"z prime above old gap",z,"exact stationary discrepancy",delta,"actual integer deficient",actual<0)

if __name__=="__main__":
    main()
    second_division()
