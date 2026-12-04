"""Direct modular and divisor-sum checks for the five-form CRT criterion."""
import json
from math import gcd,isqrt,prod
from pathlib import Path
from sympy import divisor_sigma,factorint,isprime,primerange


def external_roots(rell,h,output):
    invh=pow(h,-1,rell)
    roots=[]
    for u in range(rell):
        if output and (6*u*u-8*u-12)%rell:
            continue
        t=(u*u-5)*invh%rell
        if t and (t+1)%rell and (u+2)%rell and (u+1)%rell and (3*u+5)%rell:
            roots.append(u)
    return roots


def local_audit():
    count=0
    for l in primerange(7,263):
        for h in {a*a%l for a in range(1,l)}:
            assert external_roots(l,h,False)
            raw=any((6*u*u-8*u-12)%l==0 for u in range(l))
            assert bool(external_roots(l,h,True))==(raw and not (l==7 and h==4))
            count+=1
    # The obstructed core is otherwise compatible at every prime.
    h=401**2
    a=int(divisor_sigma(h))
    assert factorint(a)=={7:1,23029:1} and h%7==4
    assert pow(5,200,401)==1 and pow(22,(23029-1)//2,23029)==1
    assert {u for u in range(7) if (6*u*u-8*u-12)%7==0}=={1,5}
    assert not external_roots(7,h,True)
    return count


def concrete(path):
    j=json.loads(Path(path).read_text())
    h,u=j['H'],j['U']
    assert h==29**2 and u%60==36
    t,w,r,p,q=j['t'],j['w'],j['r'],j['p'],j['q']
    assert (t*h,4*w,r,p,q)==(u*u-5,t+1,u//2+1,u+1,3*u+5)
    assert all(isprime(v) for v in (t,w,r,p,q))
    assert gcd(h,t)==1 and (6*u*u-8*u-12)%(3*(1+29+29**2))==0
    actual=(1+29+29**2)*(t+1)
    required=(6*h*t-8*u+18)//3
    residual=3*actual-(6*h*t-8*u+18)
    assert actual==j['actual_sigma'] and required==j['required_sigma'] and residual!=0
    return dict(H=h,U=u,residual=residual)


if __name__=='__main__':
    import sys
    print('local prime/square-residue checks',local_audit(),'for primes 7 through 257')
    print('obstructed compatible core',401**2)
    print('five-prime control',concrete(sys.argv[1]))
