"""Arithmetic certificates for both universal reflected holes of a deficient odd core."""
from math import gcd,isqrt
from itertools import product
from sympy import divisors,symbols,resultant,primerange
def congruence(J,Q):
    units=[r for r in range(Q) if gcd(r,Q)==1];ms={x*x%Q for x in range(Q)}
    out=[]
    for m in ms:
        if gcd(m,2*m-3,Q)>1:continue
        for q in units:
            # (2m-3q)p=J-2mq+3q.
            u=2*m-3*q;w=J-2*m*q+3*q;g=gcd(u,Q)
            if w%g:continue
            n=Q//g;p0=w//g*pow(u//g,-1,n)%n if n>1 else 0
            for p in range(p0,Q,n):
                if gcd(p,Q)>1 or (Q%4==0 and p%4!=1):continue
                if (J*q*q-(2*m-3)*(p+1)-(m-5)*(q-1))%Q==0:out.append((m,p,q))
    return out
def main():
    u=symbols('u');f=6*u**3-6*u**2-2*u-13
    C=abs(int(resultant(24*u-9,f,u)));assert C==197370
    U=[(d+9)//24 for d in divisors(C) if (d+9)%24==0 and f.subs(u,(d+9)//24)%d==0]
    assert U==[1]
    print('upper d=3 double squares resultant',C,'permitted positive u',U)
    from sympy import divisor_sigma
    small=[(x*x,2*x*x-int(divisor_sigma(x*x))) for x in range(3,15,2)]
    assert small==[(9,5),(25,19),(49,41),(81,41),(121,109),(169,155)]
    print('small odd square core deficiencies',small)
    t,r=symbols('t r')
    rational_elimination=(2+3*r*(t+1))*(2*t+r+1)-2*(t+r)*(3*t+5*r-2+2*r*r)
    conic=6*t*t-(r+8)*t-4*r*r-11*r-2
    assert (rational_elimination-(r-1)*conic).expand()==0
    for ell,expected in [(7,7),(13,11)]:
        raw=[];valid=[]
        for x,t,r in product(range(ell),range(1,ell),range(1,ell)):
            m=x*x
            if (2*m*(t+r)-3*r*(t+1)-2)%ell or ((2*m-3)*(t+1)+(m-5)*(r-1)-2*r*r)%ell:continue
            raw.append((x,t,r))
            if (6*t*t-(r+8)*t-4*r*r-11*r-2)%ell==0:valid.append((x,t,r))
        assert len(raw)==expected and {v[2] for v in raw}=={1} and not valid
        print('lower d=3 t linear r squared, modulus',ell,'raw',len(raw),'with conic',len(valid))
if __name__=='__main__':main()
