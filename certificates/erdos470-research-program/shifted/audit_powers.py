"""Independent absolute index bounds for arbitrary exponents in two fixed alphabets."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def prime(x):
    return x >= 2 and all(x % h for h in range(2,isqrt(x)+1))


def smooth(x, primes):
    for p in primes:
        while x % p == 0:
            x //= p
    return x==1


def sig(q,e):
    return (q**(e+1)-1)//(q-1)


def verify(t):
    bases=(2,3,t,19)
    menu=sorted({d-1 for p in bases for d in range(2,p) if (p-1)%d==0})
    extras=set()
    for a,b,c in product(range(2),range(17),range(17)):
        m=3**a*t**b*19**c
        x=isqrt(4*m-3)
        q=(x-1)//2
        if x*x==4*m-3 and q not in bases and q>1 and q%2 and prime(q):
            extras.add(q)
    extra_tail=4*(F(2,5)**17+F(1,4)**17)/((1-F(2,5))*(1-F(1,4)))
    if t==13:
        for d in range(13):
            y=2*13**d-1
            q=isqrt(y)
            if q*q==y and prime(q) and q not in bases and smooth(q+1,bases):
                extras.add(q)
        extra_tail+=2*F(1,3)**13/(1-F(1,3))
    options={q:tuple(e for e in menu if smooth(sig(q,e),bases)) for q in extras}
    assert options==({11:(1,2)} if t==7 else {5:(1,3),7:(1,2)})
    limit=250000
    lower_mass=F(0)
    terms={}
    for m in range(2,limit+1,2):
        if not smooth(m,bases):continue
        lower_mass+=F(1,m)
        q=m-1
        if q in bases or not prime(q):continue
        e=max(options.get(q,(1,)))
        terms[q]=F(sig(q,e),q**e)
    assert set(extras)<=set(terms)
    # If a large nonlinear base is also a linear base, allowing both bounds
    # in the tail weakens the upper estimate.
    missing=prod(F(p,p-1) for p in bases[1:])-lower_mass+extra_tail
    assert 0<missing<1
    def cap(selected):
        return prod((terms[q] for q in selected),start=F(1))/(1-missing)
    full=cap(terms)
    forced=[q for q,f in terms.items() if full/f<2]
    assert all(p in forced for p in ((5,11,31,41,71) if t==7 else (5,7,11)))
    if t==7:
        assert [e for e in menu if smooth(sig(5,e),bases)]==[1]
        assert full<F(2023,1000)
        print('all powers, 3,7,19. Upper index < 2.023. Required',forced)
    else:
        assert full<F(2148,1000)
        worst=F(0)
        for v in product((0,1),repeat=4):
            if not any(v):continue
            a=prod(p**e for p,e in zip(bases,v))
            worst=max(worst,cap(q for q in terms if pow(a,(q-1)//2,q)==1))
        assert worst<F(17,10)
        print('all powers, 3,13,19. Nonsquare classes have upper index below 1.7.')
    print('allowed exponents',menu,'small nonlinear bases',options)


if __name__=='__main__':
    verify(7)
    verify(13)
