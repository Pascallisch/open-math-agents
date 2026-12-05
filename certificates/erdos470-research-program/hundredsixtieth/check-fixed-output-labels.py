from math import isqrt,prod,gcd
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def phi_val(p,n,cache=None):
    c={} if cache is None else cache
    if n not in c:
        q=prod(phi_val(p,d,c) for d in range(1,n) if n%d==0)
        x,r=divmod(p**n-1,q)
        assert r==0
        c[n]=x
    return c[n]
cases=[
 (3,4,[2,5]),(3,6,[7]),(3,8,[2,41]),
 (11,12,[13,1117]),(23,14,[71,673,2969]),(23,18,[3,163,271,1117]),
 (23,3,[7,79]),(23,7,[29,5336717]),(23,21,[7,43,170689,408030421]),
]
all_d={}
for p,d,fac in cases:
    assert all(prime(l) for l in fac) and prod(fac)==phi_val(p,d)
    ex=[l for l in fac if d%l==0]
    assert len(ex)<=1
    if ex:
        P=ex[0]
        assert not any(prime(l) and d%l==0 for l in range(P+1,d+1))
    output={l for l in fac if d%l}
    assert output and all(l% d==1 and next(t for t in range(1,d+1) if pow(p,t,l)==1)==d for l in output)
    print('p,index',p,d,'stripped exception',ex,'primitive outputs',sorted(output))
    all_d[p,d]=output
assert all(not (all_d[23,d]&all_d[23,e]) for d,e in ((3,7),(3,21),(7,21)))
assert phi_val(23,3)*phi_val(23,7)*phi_val(23,21)==sum(23**i for i in range(21))
assert all(prime(p) and p+1==2**m for p,m in [(7,3),(31,5),(127,7),(8191,13)])
print('singleton exception checked: 7,31,127,8191 with divisor sums powers of 2')
