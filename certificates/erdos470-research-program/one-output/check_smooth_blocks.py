"""Rational certificates for the one-odd-output-prime theorem with 23-smooth t-1."""
from fractions import Fraction as F
from math import isqrt, prod

def prime(n):
    return n>=2 and (n==2 or n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

def exp_upper(x):
    assert 0<=x<1
    return 1+x+x*x/(2*(1-x/3))

def block(p, saturated):
    return F(p,p-1) if saturated else F(p+1,p)

small = (3,5,7,11,13,17,19,23)
triples = []
for q in small:
    for ell in small:
        t = (q**ell-1)//(q-1)
        rest=t-1
        for r in (2,)+small:
            while rest%r==0:
                rest//=r
        if rest==1 and prime(t):
            triples.append((q,ell,t))
assert triples == [(3,3,13),(3,7,1093),(5,3,31),(7,5,2801),(13,5,30941),(17,3,307)]
print('single-power triples',triples)

def broad(t, saturated, extra=F(1)):
    # t is odd; exact pure Mersennes below a=11, and all possible mixed bases.
    mersenne = [p for p in (3,7,31,127) if p!=t]
    log_tail = F(1,1023)+F(t,(t-1)**2)
    return extra*prod(block(p,saturated) for p in mersenne)*exp_upper(log_tail)

for t,sat,extra in ((13,True,F(1)),(31,False,F(31,25)),
                    (307,False,F(307,289)),(30941,True,F(13,12))):
    cap=broad(t,sat,extra)
    assert cap<2
    print('broad upper',t,sat,float(cap))

def small_cap(t,saturated):
    amax,bmax=12,6
    pset=[2**a*t**b-1 for a in range(1,amax+1) for b in range(bmax+1)]
    finite=prod(block(p,saturated) for p in pset if p!=t and prime(p))
    # At omitted m, m>=4, so 1/(m-2)<=2/m. Count the two tails generously.
    tail=2*(F(1,2**amax)*F(t,t-1)+F(1,t**bmax*(t-1)))
    return finite*exp_upper(tail)

for t,saturated in ((3,False),(5,True),(7,False),(11,False)):
    cap=small_cap(t,saturated)
    if t == 11:
        # Replace the squarefree 3 block by the classical sigma(3^4)=121 block.
        cap *= F(121, 108)
    assert cap<2
    print('small upper',t,saturated,float(cap))

# One-odd-prime outputs with restricted perfect-power repunits.
base = F(4,3)*F(8,7)*F(31,30)*F(127,126)
Q = 10**6
def one_small(t,tail=F(0)):
    return F(5,4)*base*exp_upper(F(1,1023)+F(t,(t-1)**2)+tail)

def exp_elementary(x):
    # Geometric remainder starting with term k=128 suffices also at x=23.
    v=F(1); total=F(1)
    for k in range(1,128):
        v=v*x/k
        total+=v
    return total+(v*x/128)/(1-F(x,129))

for begin,end,den in [(149,1000,9),(1000,10000,13),(10000,100000,18),(100000,320000,23)]:
    assert exp_elementary(den) < F(begin**2*(Q-1),Q)
    r=F(19,Q-1)+F(end-1,2*(Q-1)*den)
    cap=one_small(begin,r)
    assert cap<2
    print('large-prime output interval',begin,end,float(cap))
assert one_small(320000,F(711,100000))<2
print('at most 711 further large even blocks',float(one_small(320000,F(711,100000))))
for t in (59,83,107):
    ell=(t-1)//2
    assert prime(ell) and 3**(ell-1)>t
    assert exp_elementary(8)<F(t*t*(Q-1),Q)
    r=F(1,Q-1)*(1+F(ell-1,8))
    # These small safe primes have no normal even block at all.
    cap=broad(t,False)*exp_upper(r)
    assert cap<2
    print('small safe output',t,float(cap))
