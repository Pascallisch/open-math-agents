from math import gcd, isqrt, lcm
from collections import defaultdict

A, B = 8633, 8064
M = 2 * B
CASES = (2464, 6064, 8584)
def geometric(r):
    return ((((r+1)*r+1)*r+1)*r+1)*r+1
def factors(r):
    return (r+1, r*r+r+1, r*r-r+1)
def sign(p, n):
    if n % p == 0:
        return 0
    return 1 if pow(n, (p-1)//2, p) == 1 else -1

pchars = {}
for p in (89, 97):
    d = defaultdict(list)
    for r in range(1,p):
        s = tuple(sign(p,x) for x in factors(r))
        if 0 not in s:
            d[s].append(r)
    pchars[p] = d
pairs = [(x,y) for s,xs in pchars[89].items()
         for x in xs for y in pchars[97].get(s,())]
byk = defaultdict(list)
for x,y in pairs:
    r = x+89*((y-x)*pow(89,-1,97)%97)
    byk[-r*pow(geometric(r),-1,A)%A].append((x,y))
sq = {z*z*A%M for z in range(M) if gcd(z,M)==1}
byw = defaultdict(list)
for r in range(17,M,24):
    if gcd(r,M)>1:
        continue
    k = (B+1-r)*pow(r,-5,M)%M
    if (r+k*geometric(r))%M in sq:
        byw[k].append(r)
assert (len(pairs),len(byk),sum(map(len,byw.values())),len(byw)) == (990,842,288,96)
assert tuple(k for k in range(1,A) if k in byk and k in byw) == CASES
for k in CASES:
    print('k and CRT rows:', k, byk[k], byw[k])

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def splits(p,n):
    return sign(p,n) == 1
def all_rows(p,k):
    """Necessary rows mod a single odd p outside 2B; no artificial largeness cut."""
    if A % p == 0:
        rp = {row[(89,97).index(p)] for row in byk[k]}
        # Divide by p only after lifting to p^2; Z is coprime to the seed.
        return [r for r0 in sorted(rp) for r in range(r0,p*p,p)
                if sign(p,(r+k*geometric(r))//p*pow(A//p,-1,p))==1]
    out = []
    for r in range(p):
        f = (r+k*geometric(r))*pow(A,-1,p)%p
        if sign(p,f)<0 or (f==0 and (p==5 or geometric(r)%p==0 or r==0)):
            continue
        if (r==0 and (p<=13 or geometric(r)%p==0 or k%p==0)):
            continue
        if geometric(r)%p==0 and not splits(p,A*r):
            continue
        if k%p==0 and not splits(p,A*r):
            continue
        out.append(r)
    return out

# The curve is smooth: reduction of its polynomial is squarefree mod one
# explicitly found good odd prime, using the Euclidean algorithm over F_p.
def squarefree(k,p):
    def trim(xs):
        while xs and xs[-1]%p==0: xs.pop()
        return xs
    x = [k,k+1,k,k,k,k]
    if k%p==0:
        return False
    y = trim([i*x[i]%p for i in range(1,6)])
    while y:
        while x and len(x)>=len(y):
            q=x[-1]*pow(y[-1],-1,p)%p
            off=len(x)-len(y)
            for j,t in enumerate(y):
                x[off+j]=(x[off+j]-q*t)%p
            trim(x)
        x,y=y,x
    return len(x)==1
ps=[p for p in range(3,500) if prime(p) and B%p]
for k in CASES:
    good=next(p for p in ps if A%p and squarefree(k,p))
    empties=[p for p in ps if not all_rows(p,k)]
    print(k,'good reduction:',good,'empty rows:',empties,
          '89^2 / 97^2 row counts:',*[len(all_rows(p,k)) for p in (89,97)])
    assert 5 in empties

possible5={(r,k) for r in range(1,5) for k in range(5)
           if (r+k*geometric(r))%5 in {A%5,4*A%5}}
assert possible5 == {(1,1),(1,2),(2,0),(2,2),(3,0),(3,1)}
kmin=next(k for k in range(1,A*M*5) if k%A in byk and k%M in byw
          and any((r,k%5) in possible5 for r in range(1,5)))
print('5-compatible minimum:',kmin,'CRT',byk[kmin%A],byw[kmin%M])
assert kmin>A
small=[k for k in range(1,kmin) if k%A in byk and k%M in byw]
print('all CRT controls below 5-compatible minimum:',small)

T=lcm(*(p**e*(p-1) for p,e in ((2,8),(3,2),(5,1),(7,1),(89,1),(97,1))))
assert T == 7657816320
def geom_mod(r,n,m):
    if n==0: return (1,0)
    b,g=geom_mod(r,n//2,m)
    h=g*(1+b)%m
    q=b*b%m
    return (q*r%m,(h+q)%m) if n%2 else (q,h)
for m in (256,9,5,7,89,97):
    assert all(geom_mod(r,T,m)==(1,0) for r in range(m) if gcd(r,m)==1)
print('common exponent period:',T)
assert kmin==14632
