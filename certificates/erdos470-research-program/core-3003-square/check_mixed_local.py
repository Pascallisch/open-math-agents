"""Independent polynomial/Newton and real-height checks for the mixed branch."""
from math import gcd,prod
from sympy import symbols, expand, Poly, factorint

X=22022
K=X-1
v=11011
V=819*v
a=5453
J=a*a-a+2-v
z=349952920235333


def verify_all_moduli():
    # Clear all rational-function denominators before differentiating.
    T,L,B=symbols('T L B')
    S=lambda x:x*x+x+1
    n=(J-1)//2
    u=(v*B+(a-1)//2)/n
    p=u*J+1-a
    q=X*J*B-a*(J-1)-1
    j=u+1-a*(a*a+1-v)
    assert expand((X*B-1)*(p*p+p+1)*(q+1)-X*B*p*p*q-p*v+j)==0
    assert expand(p-X*B-u)==0 and J-1>V
    exceptions=set(factorint(X*J+a-1))|set(factorint(X*J-a*(J-1)-1))
    assert exceptions-{2}=={5,37,8209,1077371,110543,890893}
    for ell in exceptions-{2}:
        assert gcd(X,ell)==1 and ((X**3*J+a-1)*(X**3*J-a*(J-1)-1))%ell
    assert gcd(K,(J-1)*prod(exceptions))==1
    for ell,t,seed in ((349,2,54),(42577,4,10017)):
        F=Poly(K*S(t)*S(T)*(z*z+z*t*T+(t*T)**2)-(X*z*z-1)*(t*T)**2,T)
        dF=F.diff()
        root=seed
        modulus=ell
        for power in (1,2,4,8,16,32):
            assert modulus==ell**power
            assert int(F.eval(root))%modulus==0 and gcd(int(dF.eval(root)),ell)==1
            s=z*pow(t*root,-1,modulus)%modulus
            assert (t*root*s-z)%modulus==0
            assert (K*S(t)*S(root)*S(s)-(X*z*z-1))%modulus==0
            modulus*=modulus
            root=(root-int(F.eval(root))*pow(int(dF.eval(root)),-1,modulus))%modulus
        assert (v*z*z+(a-1)//2)%n==0
        pp=int(p.subs(B,z*z));qq=int(q.subs(B,z*z))
        assert pp*qq%ell
    # Independent symbolic checks of the second division once r is in its exact residue class.
    u,h,k,Vsmall=symbols('u h k Vsmall')
    aa=h-1
    r=aa*(aa*aa+1-Vsmall)+k*(u*h+1)
    p=k*u*u+u*(h*h-3*h+4-Vsmall)+2-h
    assert expand((1+u*h)*p-u*u*(r+2-Vsmall)-(4-Vsmall)*u-2+h*(u+1))==0
    print('Endpoint and second division identities, six exceptional primes, and two denominator lifts through power 32 passed.')


if __name__=='__main__':
    verify_all_moduli()
