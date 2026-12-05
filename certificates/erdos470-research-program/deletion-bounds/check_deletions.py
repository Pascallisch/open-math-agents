"""Exercise every two-deletion inequality on exact primitive crossings of rational indices."""
from itertools import combinations, product
from math import gcd, isqrt, prod
from sympy import symbols, expand
from fractions import Fraction


def geo(p, a):
    return (p**(a+1)-1)//(p-1)


def cases():
    ct=0
    branches={-1:0,1:0}
    primes=(3,5,7,11,13,17,19,23,29,31,37,41,43)
    for p,q in combinations(primes,2):
        for a,b in product(range(1,5),repeat=2):
            P,Q=p**a,q**b
            sa,sb=geo(p,a),geo(q,b)
            for X in range(1,181):
                if gcd(p*q,X)>1: continue
                low=max(X,2*X*P*Q//(sa*sb)+1)
                hi=min(2*X-1,(2*X*(P//p)*Q-1)//(geo(p,a-1)*sb),
                       (2*X*P*(Q//q)-1)//(sa*geo(q,b-1)))
                for A in range(low,hi+1):
                    if gcd(A,X)>1: continue
                    D=2*X-A
                    lam=D*p-2*X
                    J=2*X*(p-1)-lam*q
                    assert J>0 and lam and D*p<4*X
                    branches[1 if lam>0 else -1]+=1
                    assert q<4*X**2 and P*Q<(64*X)**8
                    assert P<2*X*p*Q and Q<2*X*q*P
                    assert J*P*Q<A*(p*P+p*q*Q)
                    assert J*P*Q<A*(p*q*P+q*Q)
                    if lam<0:
                        assert P*(-lam)<A
                    if a==b==3:
                        U=J*p**3-A*q
                        assert 0<U and U*q*q<A*p**4
                    ct+=1
    assert min(branches.values())>0
    return ct,branches


p,d,l,j=symbols('p d l j')
a=d*p-d-l
f=d**2*p**3-a*((d*p-l)*(p-1)-j)
assert expand(f-d*(d+l)*p**2-a*((d*p-l)+j+l*p))==0
assert expand(f-(2*d*(d+l)*p**2+d*p*j)-
              (l*(d+l)-p*(d*d+3*d*l+l*l)-(d+l)*j))==0
assert 2*Fraction(1,8)+2*Fraction(1,4)+2*Fraction(1,64)<1
print('Two symbolic cubic identities and worst T=64 height comparison passed.')
print('Rational crossings and signs of Dp−2X:',cases())


def trial_prime(n):
    return n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2))


sample_p,sample_q=1000121,1667067357413
assert trial_prime(sample_p) and trial_prime(sample_q)
x,a=2500301,5000597
def sign(i,j):
    return a*geo(sample_p,i)*geo(sample_q,j)-2*x*sample_p**i*sample_q**j
assert sign(4,2)>0>max(sign(3,2),sign(4,1))
print('Large prime rational (4,2) crossing and both deficient deletions independently verified.')


def inspect_atoms(factors,selected):
    index=Fraction(1)
    for p,e in factors:
        if p not in selected:
            index*=Fraction(geo(p,e),p**e)
    t=len(selected)
    X=index.denominator
    atoms=sorted((value,kind,p,e) for p,e in factors if p in selected
                 for value,kind in ((p,0),(p**e,1)))
    active={}
    finished={}
    budget=X
    for m,kind,p,e in atoms:
        lim=index*prod(active.values())*prod(finished.values())
        assert lim!=2 and lim.denominator<=budget and m<=8*t*budget
        if kind==0:
            active[p]=Fraction(p,p-1)
        else:
            del active[p]
            finished[p]=Fraction(geo(p,e),p**e)
        budget*=m
    assert prod(p**e for p,e in factors if p in selected) <= (8*t*X)**(4**t-2**t)


fixtures=0
for bases in combinations((3,5,7,11,13,17,19),3):
    for exps in product(range(1,6),repeat=3):
        sig=prod(geo(p,e) for p,e in zip(bases,exps))
        n=prod(p**e for p,e in zip(bases,exps))
        if sig<=2*n or any(sig*geo(p,e-1)*p>=2*n*geo(p,e) for p,e in zip(bases,exps)):
            continue
        for t in (1,2,3):
            for selected in combinations(bases,t):
                inspect_atoms(list(zip(bases,exps)),selected)
                fixtures+=1
assert fixtures>20
print('Exact sorted-prefix and reduced-height checks on actual odd primitive deletions:',fixtures)
