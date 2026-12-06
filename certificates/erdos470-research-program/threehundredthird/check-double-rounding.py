"""Check exact polynomials and signed row identities, not analytic scope."""
from itertools import combinations
from math import gcd, isqrt
from sympy import expand, symbols


def symbolic():
    p,d,j,h,v=symbols('p d j h v')
    w=d*j*p-h*h-j*h
    q=h*p+h+d-j-6
    eliminate=j*(d*p-h)*p*p-q*q-(j+6)*q-j*j
    C=d*d-(j+6)*d+j*j
    c=2*d-j-6
    rhs=(2*h*h+c*h)*p+h*h+c*h+C
    assert expand(eliminate-(w*p*p-rhs))==0
    second=(v-2*d*j)*p*p-(2*d-3*j-6)*h*p-(d*j-2*v)*p-(2*d-2*j-6)*h-C+v
    assert expand(second.subs(v,w)-eliminate)==0
    S,z,M,d2=symbols('S z M d2')
    small=2*M*p*p-S*(p*p+p+1)
    assert expand(small.subs(S,2*M-d) - (d+(p+1)*(d*p-2*M)))==0
    last=(2*M*p*p-d2*z)*(z+1)-(d2-6)
    assert expand(last.subs(d2,2*M*p*p-S*(p*p+p+1)) -
                 (S*(p*p+p+1)*(z*z+z+1)-2*M*p*p*z*z+6))==0
    return 4


def controls():
    primes=[p for p in range(7,241)
            if all(p%q for q in range(2,isqrt(p)+1))]
    checked=positive=0
    for p,z in combinations(primes,2):
        den=p*p*z*z
        u=(p*p+p+1)*(z*z+z+1)-den
        g=gcd(4*u,den)
        if 6%g:continue
        mod=den//g
        # Independently find S ≡ 0 mod 4 satisfying the signed linear equation.
        S=4*((-6//g)*pow(4*u//g,-1,mod)%mod+mod)
        d,r=divmod(S*u+6,den)
        assert r==0
        M=(S+d)//2
        dp=2*M*p*p-S*(p*p+p+1)
        h=d*p-2*M
        j=2*M*p*p-z*dp
        assert dp==d+h*(p+1)==j*(z+1)+6
        assert (d*p-h)*p*p==j*(z*z+z+1)+6*z
        n=d*j
        c=2*d-j-6
        C=d*d-(j+6)*d+j*j
        w=n*p-h*h-j*h
        assert w*p*p==(2*h*h+c*h)*p+h*h+c*h+C
        assert (w-2*n)*p*p==(c-2*j)*h*p+(n-2*w)*p+(c-j)*h+C-w
        if h>0 and j>0:
            D=d+j+6
            assert h*p<=D or (h*p-D)**2<=n*p**3
            assert p<10**6*n*D*D
            positive+=1
        checked+=1
    return checked,positive


if __name__=='__main__':
    n=symbolic()
    total,npos=controls()
    print(f'{n} independent polynomial identities; {total} formal exact signed pairs including {npos} with positive h and j')
    print('Formal S is not assumed to be the actual divisor sum of M.')
