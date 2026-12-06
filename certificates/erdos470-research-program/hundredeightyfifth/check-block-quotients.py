"""Necessary local image of the signed block quotient, at arbitrary rank."""
from math import gcd,isqrt,prod
B=9*313*17047**4*2159636974787**2
S=13*314*sum(17047**j for j in range(5))*sum(2159636974787**j for j in range(3))
assert S==2*13*157*95467*84453435623223761*48854911779665276071
L=312
OLD=(9*313*17047*2159636974787)
OFF=(-22,-20,-16,14)
P=(2,3,5,7,13,17,19,23,27,29,31,37,41,43,47,53,59,61,67,73,79,89,97,101,109,113,127,131,137,139,151,157,163,181,193,199,211,223,229,241,257,271,277,281,313,337,379,433,457,521,547,577,601,631,661,673,691,727,769,859,937,1249)

def geom(q,p):
    if q%p==1:return 313%p
    return (pow(q,313,p)-1)*pow(q-1,-1,p)%p

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def gens(p):
    # Exact finite subgroup of pairs (x^312, F(x)) at unit inputs and unit outputs.
    n=p-1
    g=next(g for g in range(1,p) if len({pow(g,k,p) for k in range(n)})==n)
    X=[pow(g,k,p) for k in range(n)]; logs={x:i for i,x in enumerate(X)}
    y=geom(g,p); assert y
    t=logs[y]; order=n//gcd(n,L); step=gcd(n,t*order)
    for i,x in enumerate(X):
        f=geom(x,p)
        if f: step=gcd(step,logs[f]-t*i)
    G={}
    for i in range(order):
        xi=pow(g,i*L,p)
        G[xi]={pow(g,t*i+j*step,p) for j in range(n//step)}
    return G

def permitted(p,route):
    assert prime(p) and gcd(p-1,313)==1
    G=gens(p)
    # q=ell or one of the other fresh primes can equal ell only if ell>68
    # and ell divides neither the fixed seed nor its output. Even if the same
    # option is included too often this is only a necessary local relaxation.
    fresh=(p>68 and (B*S)%p!=0)
    U={}
    for x,ys in G.items():
        U.setdefault(B*x%p,set()).update(S*y%p for y in ys)
    if fresh:U[0]={S*y%p for ys in G.values() for y in ys}
    allowed=set()
    for q in range(0 if fresh else 1,p):
        f=geom(q,p)
        if not f:
            # For this wheel, only q=1 modulo 313 gives zero. At 313
            # the fixed core is 0, while the exact equality has output -8.
            assert p==313 and q==1 and B%p==0
            continue
        xq=pow(q,L,p); inv=pow(f,-1,p)
        for u,V in U.items():
            if not q and not u:continue # q is fresh, not in U
            C=u*xq%p
            if route=='half' and C in (7%p,-1%p):continue
            if route=='four' and any((C+t)%p==0 for t in OFF):continue
            h=(u-4*q)*inv%p
            if (2*h*xq+8*(q-1))%p in V:allowed.add(h)
    return allowed

assert B%32==9
for q in range(1,32,2):
    assert pow(q,L,32)==1
    f=sum(pow(q,k,32) for k in range(313))%32
    assert (13*f+4*q)%32==9 and f&1
Q=95467
assert prime(Q) and gcd(313,Q-1)==1
# At this fixed output C=4. No q=Q since it would divide sigma(B).
# The geometric sum is a unit. The ratio follows from (q−1)F=q^313−1,
# and also gives 0 for q=1, where F=313 is a unit.
OUT={(-4*(q-1)*pow(pow(q,L,Q),-1,Q))%Q for q in range(1,Q)}
cap=1_000_000
wheel=[p for p in P if p!=2 and prime(p)]
for route in ('core','half','four'):
    surv=list(range(13,cap+1,32))
    print(route,len(surv),'starting mod-32 candidates')
    for p in wheel:
        r=permitted(p,route)
        assert r
        surv=[h for h in surv if h%p in r]
    surv=[h for h in surv if h%Q in OUT]
    print('  primes checked:',len(wheel)+1,'final count:',len(surv),'least:',surv[:12])
assert OUT
