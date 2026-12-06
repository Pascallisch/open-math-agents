"""Signed identities on exact formal data, genuine one-block control, and root lifts."""
from itertools import combinations, product
from math import gcd, isqrt


def ps(p, e):
    return (p**(e+1)-1)//(p-1)


def primes_to(lim):
    return [p for p in range(2,lim+1)
            if all(p%k for k in range(2,isqrt(p)+1))]


def formal_cases(P):
    count=mixed=squares=0
    for p,z in combinations(P,2):
        for a,b in product((2,4,6),repeat=2):
            qp,qz=p**a,z**b
            f=ps(p,a)*ps(z,b)
            t0=qp*qz
            spread=f-t0
            div=gcd(4*spread,t0)
            if 6%div:
                continue
            mod=t0//div
            u=(-6//div)*pow(4*spread//div,-1,mod)%mod+mod
            S=4*u
            d,rem=divmod(S*spread+6,t0)
            assert rem==0
            M=(S+d)//2
            assert M%2==1 and 2*M-S==d
            assert S*f==2*M*t0-6
            if gcd(M,p*z)>1:
                continue
            dq=2*M*qp-S*ps(p,a)
            dp=2*M*qz-S*ps(z,b)
            jz=2*M*qp-dq*z
            jp=2*M*qz-dp*p
            assert dq>0 and dp>0
            assert jz== (S*ps(p,a)-6*(z-1))//qz and jz>0
            assert jp== (S*ps(z,b)-6*(p-1))//qp and jp>0
            assert jz*ps(z,b-1)==dq-6 and jp*ps(p,a-1)==dp-6
            G=S*p*z-2*M*(p-1)*(z-1)
            assert 0<G*t0<=S*(z*qz+p*qp)
            count+=1
            if a!=2 or b!=2:
                mixed+=1
                continue
            squares+=1
            s=p+z
            t=p*z
            cs=s*s+s+1
            bs=t*(s-1)+cs
            k=d*t-S*(s-1)
            m=d*s-k
            ll=(2*d+m)*s+d-m
            ff=(m*m+d*m+d*d)**2-6*d*(2*d+m)**2
            assert m>0 and S*bs==d*t*t-6 and k*t==S*cs+6
            assert m*bs==d*(s*cs-t*(2*s+1))-6*(s-1)
            assert S*ll==(d*s-m)**2-6*d and ff and ff%ll==0
            assert jz%4==0 and jz*(z*z+z+1)+6*z==2*M*p*p
            assert (2*jz*z+jz+6)**2-8*M*jz*p*p==-3*(jz-6)*(jz+2)
    return count,mixed,squares


def lifts(P):
    controls=roots=0
    for p in P:
        for j in range(8,min(80,p-2),4):
            disc=-3*(j-6)*(j+2)
            if gcd(2*j*disc,p)>1:
                continue
            f=lambda z:j*z*z+(j+6)*z+j
            deriv=lambda z:2*j*z+j+6
            base=[z for z in range(p) if f(z)%p==0]
            lift=sorted(z+p*((-f(z)//p)*pow(deriv(z),-1,p)%p) for z in base)
            brute=[z for z in range(p*p) if f(z)%(p*p)==0]
            assert lift==brute and len(brute)<=2
            controls+=1
            roots+=len(brute)
    return controls,roots


if __name__=='__main__':
    P=primes_to(137)[3:]
    total,mixed,squares=formal_cases(P)
    controls,roots=lifts(P)
    M,p,a=35,3,2
    S=sum(k for k in range(1,M+1) if M%k==0)
    H=M*p**a
    d=2*M-S
    assert 2*H-S*ps(p,a)==6
    assert (2*M-d*p)*ps(p,a-1)==d-6
    print(f'{total} symbolic signed pair controls: {mixed} higher-height and {squares} squares; S not asserted to equal sigma(M)')
    print(f'{controls} modulus-p-squared brute force comparisons, {roots} exact roots')
    print('Genuine one-block control H=315, M=35, p=3, a=2 (outside the large-prime exclusion)')
    allowed={}
    for ell in (5,7):
        allowed[ell]=[j for j in range(ell) if any(
            (j*(z*z+z+1)+6*z)%ell==0 for z in range(1,ell))]
    assert allowed=={5:[1,3,4],7:[4,5,6]}
    assert [j for j in range(4,49,4) if all(j%ell in allowed[ell] for ell in allowed)]==[4,48]
    for mod in (49,125):
        assert all((v*v+6300)%mod for v in range(mod))
    print('5/7 finite table certifies j>=48 after j=4 exclusion; j=48 fails at 49 and 125')
