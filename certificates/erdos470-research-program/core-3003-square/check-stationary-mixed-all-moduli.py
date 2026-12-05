"""Replay true terminal controls and both nonsingular denominator lifts."""
from itertools import product
from math import gcd,isqrt,prod

v=11011
X,K=2*v,2*v-1
a=5453
J=a*a-a+2-v
n=(J-1)//2
z0=349952920235333
DENS={349:(2,54,67,281,299),42577:(4,10017,21687,661,20537)}
EXC={5:(3,2),37:(26,31),8209:(5610,6249),1077371:(323337,926699),110543:(21977,88713),890893:(767001,455997)}

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def S(p):
    return 1+p+p*p

def lift(ell,exponent):
    t,r,expect,target_mod,slope_mod=DENS[ell]
    current=ell
    for idx in range(1,exponent+1):
        s=(z0*pow(t*r,-1,current))%current
        target=((X*z0*z0-1)*pow(K,-1,current))%current
        slope=S(t)*((2*r+1)*S(s)-S(r)*(2*s+1)*s*pow(r,-1,ell))%ell
        assert (S(t)*S(r)*S(s)-target)%current==0
        if idx==1:
            assert (s,target,slope)==(expect,target_mod,slope_mod)
        if idx==exponent:
            return t,r,s
        larger=current*ell
        next_s=z0*pow(t*r,-1,larger)%larger
        next_target=(X*z0*z0-1)*pow(K,-1,larger)%larger
        discrepancy=(S(t)*S(r)*S(next_s)-next_target)%larger
        assert discrepancy%current==0
        r+=current*((-discrepancy//current)*pow(slope,-1,ell)%ell)
        current=larger

def CRT(residues):
    x,mod=0,1
    for value,m in residues:
        x+=mod*((value-x)*pow(mod,-1,m)%m)
        mod*=m
    return x%mod,mod

def evaluate(B):
    u,remainder=divmod(v*B+(a-1)//2,n)
    assert remainder==0 and u%2==1
    p=J*u+1-a
    q=X*J*B-a*(J-1)-1
    return u,p,q

def main():
    assert n==349*42577 and all(prime(p) for p in (*DENS,*EXC))
    assert X*J+a-1==2*37*8209*1077371 and X*J-a*(J-1)-1==5*110543*890893
    for ell,(P,Q) in EXC.items():
        assert ((X**3*J+a-1)*pow(J-1,-1,ell)%ell,(X**3*J-a*(J-1)-1)%ell)==(P,Q)
    print("exceptional prime output pairs",len(EXC))
    for ell in DENS:
        for e in range(1,9):
            t,r,s=lift(ell,e)
            assert (t*r*s-z0)%ell**e==0
            assert (K*S(t)*S(r)*S(s)-X*z0*z0+1)%ell**e==0
        print("nonsingular lift",ell,"through power",8)
    count=0
    for e,f,g in product((2,3,5),(2,3,4),(1,2)):
        moduli={2:5,3:2,7:1,19:2,61:1,349:e,42577:f,**{p:g for p in EXC}}
        triples=[]
        for p,h in moduli.items():
            m=p**h
            residue=lift(p,h) if p in DENS else (X,-1,-1) if p in EXC else (-1,-1,-1)
            triples.append((residue,m))
        fresh=[CRT([(rs[j],m) for rs,m in triples]) for j in range(3)]
        T=fresh[0][1]
        vals=[r+(i+1)*T for i,(r,_) in enumerate(fresh)]+[2*T-1,4*T-1]
        B=prod(nr*nr for nr in vals)
        sig=prod(S(nr) for nr in vals)
        assert (X*B-K*sig-1)%T==0 and (B-1)%K==0
        u,p,q=evaluate(B)
        assert gcd(p*q,T)==1 and q>819*v*p
        r=a*(a*a+1-v)
        j=u+1-r
        assert 1<=j<=u and p==X*B+u
        assert (X*B-1)*(p*p+p+1)*(q+1)-X*B*p*p*q==p*v-j
        count+=1
    print("simultaneous high prime-power CRT and exact terminal controls",count)
    print("explicit true prime anchor outputs",evaluate(z0*z0)[1:])

if __name__=="__main__":
    main()
