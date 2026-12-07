"""Check local units and support for the 317,631,953 two-equation construction."""
from math import gcd, isqrt, prod

g0 = 317**4 * 631
fixed = g0 * 953**2
a = 104 * sum(317**i for i in range(5)) * 632 * (953**2 + 953 + 1)
b = 105 * fixed
assert a == 605342824863301205824 and b == 607633218947994367695
assert gcd(a,b) == gcd(a*b,19*157) == gcd(b,176) == 1


def local(ell, power, kappa):
    if a % ell == 0:
        z = 1
        t = (a+kappa)*pow(b-a,-1,power) % power
        s = (b*t-kappa-157)*pow(kappa,-1,power) % power
    elif b % ell == 0:
        t = 1
        z = (b-kappa)*pow(2*a,-1,power) % power
        s = (b-kappa-157)*pow(kappa,-1,power) % power
    elif kappa % ell == 0:
        s = 1
        t = (157+2*kappa)*pow(b,-1,power) % power
        z = (b*t-kappa)*pow(a*(t+1),-1,power) % power
    else:
        t = next(i for i in range(1,ell) if ((i+1)*(b*i-kappa)*(b*i-kappa-157)) % ell)
        s = (b*t-kappa-157)*pow(kappa,-1,power) % power
        z = (b*t-kappa)*pow(a*(t+1),-1,power) % power
    assert gcd(t*s*z,power) == 1
    assert (b*t-a*(t+1)*z-kappa) % power == 0
    assert (kappa*(s+1)-b*t+157) % power == 0
    assert (a*z*(t+1)*(s+1)-b*t*s-157) % power == 0
    if (b*157) % ell == 0:
        assert ((t+1)*(s+1)) % ell
    return t,s,z


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def crt(rows):
    x,mod = 0,1
    for v,m in rows:
        x += mod*((v-x)*pow(mod,-1,m)%m)
        mod *= m
    return x


if __name__=='__main__':
    primes=sorted({n for n in range(2,1000) if prime(n)} | {5023,2961121})
    powers=[(2,2**10),(3,3**4),(5,25),(11,121),(19,19**3),(157,157**2),(317,317**4),(631,631),(953,953**2),(101,101**2)]
    modulus=prod(m for ell,m in powers)
    accepted = [k for k in range(1,501) if gcd(k,157*a*b*(b+157))==gcd(k+157,b)==1]
    for kappa in accepted:
        for ell in primes:
            for exponent in range(1,5):
                local(ell,ell**exponent,kappa)
        roots=[local(ell,m,kappa) for ell,m in powers]
        T,S,Z=[crt([(row[i],m) for row,(ell,m) in zip(roots,powers)]) for i in range(3)]
        assert gcd(T*S*Z,modulus)==1
        assert (b*T - a*(T+1)*Z - kappa) % modulus == (kappa*(S+1)-b*T+157) % modulus == 0
    divs=[d for d in range(1,943) if (315*fixed)%d==0]
    sums={0}
    for d in divs:
        sums|={x+d for x in sums}
    assert 942 not in sums
    print('Checked',len(accepted),'admissible defects through 500;',4*len(primes)*len(accepted),'prime-power unit triples and CRT modulus',modulus)
    print('Examples:',accepted[:8])
    print('Eligible divisors through 942:',divs,'; 942 is missed.')
    pairs=[
        (114138185091085441821355731178559690643318013,3650218569040959301691609655759315418787731868883310605828357361),
        (9307658458038924387820004457185320178449213,227704628586320410453580678883444150925196301180612747679060627385091794272277046031963780351921)]
    for t,s in pairs:
        Q=fixed*t*s
        sigma=(a//104)*(t+1)*(s+1)
        k=b*t-a*(t+1)
        F=104*sigma-105*Q-157
        assert F==b*t-157-k*(s+1)<0
        assert gcd(Q,sigma)==gcd(sigma,105*157)==1
        assert (k-19)%(a*b)==0
        print('Certified prime control, negative F; gcds clear; k=19 mod ab:',t)
    assert F%25197863961600==0
