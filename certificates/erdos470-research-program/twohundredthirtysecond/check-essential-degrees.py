"""Exact controls for layer weights, first crossings and the H=3 paired lift."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod


def sigma(n):
    return sum({d for r in range(1, isqrt(n)+1) if n % r == 0 for d in (r,n//r)})


def prime_list(n):
    mask=bytearray(b'\x01')*(n+1)
    mask[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if mask[p]:
            mask[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(3,n+1) if mask[p]]


def first_crossing(h, first, modulus, cap=250000):
    s=sigma(h)
    ps=[]
    P=I=1
    for q in prime_list(cap):
        if q<first or q%modulus!=1 or h%q==0:
            continue
        ps.append(q)
        P*=q
        I*=q+1
        if s*I>2*h*P:
            assert s*(I//(q+1))<2*h*(P//q)
            return ps,P,s*I-2*h*P
        assert s*I!=2*h*P
    raise AssertionError((h,first,modulus,cap))


def check_layers(h, ps, P, E, terminal, exponent=1, limit=10):
    s=sigma(h)
    p=min(ps)
    Q=terminal*sigma(terminal**(exponent-1))
    assert 0<E*Q<2*h*P
    # P times elementary symmetric sums, from the coefficients of ∏(p_i+x).
    coeff=[1]+[0]*limit
    for q in ps:
        coeff=[q*coeff[j]+(coeff[j-1] if j else 0) for j in range(limit+1)]
    scale=P//prod(ps)
    assert scale*coeff[0]==P
    if len(ps)<=12:
        old=[d for d in range(1,h+1) if h%d==0]
        for j in range(1,limit+1):
            ds={d*P//prod(R) for R,d in product(combinations(ps,j),old)}
            assert all(h*P%v==0 and v<h*P and v*p**j<=h*P for v in ds)
            assert sum(ds)==s*scale*coeff[j]
    # 2(x−1)/(x+1) <= log(x) for x>=1; a rational lower bound for Λ.
    v=F(2*h,s)
    floor=2*(v-1)/(v+1)
    if scale!=1:
        floor/=2
    essential=[]
    floors={}
    for j in range(1,limit+1):
        mass=s*scale*coeff[j]
        if mass>E:
            essential.append(j)
            floors[j]=(p**j*(mass-E)+h*P-1)//(h*P)
        if j*(j-1)<=p*floor:
            assert F(scale*coeff[j],P)>=floor**j/factorial(j)*(1-j*(j-1)/(2*p*floor))
            if floor**j/factorial(j)>=F(8*h,s*Q):
                assert mass>2*E and floors[j]>=F(s*p**j,4*h)*floor**j/factorial(j)
    print(f'H={h} p={p} q={terminal}^{exponent} rank={len(ps)} essential={essential} coin-count floors={floors}')


for h,first,mod in [(3,5,4),(3,101,4),(3,211,2),(15,101,4),(315,509,4)]:
    ps,P,E=first_crossing(h,first,mod)
    check_layers(h,ps,P,E,ps[-1])

# 945 has arbitrary-power support in the exterior factor and all proper divisors deficient.
assert sigma(945)-2*945==30 and all(sigma(945//q)<2*(945//q) for q in (3,5,7))
check_layers(5,[3,7],189,30,3,3)

# Verify the specialist's paired example by a separate divisor-list complement.
ps,P,E=first_crossing(3,5,4)
N=3*P
reported_Q={966773,1045213,1185665,1313845,2166905,2331629,
            3696485,4096105,4833865,5226065,17768621}
selected={1,5}|{u*v for u,v in product((1,3),reported_Q)}
all_primes=[3]+ps
proper={prod(R) for j in range(len(all_primes)) for R in combinations(all_primes,j)}
assert len(selected)==24 and selected<=proper and sum(selected)==E
assert sum(proper-selected)==N
assert set(all_primes)=={3,5,13,17,29,37,41,53}
assert all(2*N//r>prod(s+1 for s in all_primes if s!=r) for r in all_primes)
assert sum(d for d in selected if d%53==0)//53==3179748
mass=sum(3 if d%3==0 else 1 for d in proper-selected)
lower=3+(min(ps)-1)*(6-sigma(3))
assert mass>=lower and mass%4==3
print(f'Independent paired control: {len(selected)} excess coins, {len(proper-selected)} complementary coins, N={N}, old mass={mass} (floor {lower})')
