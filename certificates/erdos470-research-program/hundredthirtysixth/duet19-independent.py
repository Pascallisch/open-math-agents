"""Director's exact replay of Duet 19 named positives and singleton-pair orbit endpoints."""
from math import gcd,isqrt,prod
from sympy import divisor_sigma, divisors,isprime
listed={105:[11,11*547*1291],1155:[547*1291],
        1365:[67*1451,83*283],8715:[13*283],13965:[61*229]}
for X,vs in listed.items():
    S=int(divisor_sigma(X))
    for V in vs:
        assert gcd(X,V)==1
        D=2*X*V-S*int(divisor_sigma(V))
        assert D==gcd(2*X,S)
        print('named actual precursor',X,V,'D=',D)
def pair_steps(X):
    S=int(divisor_sigma(X));D=2*X-S
    M=S*S+S*D+D*D
    assert D>0
    out=[]
    for f in divisors(M):
        if f*f>=M:break
        p,a=divmod(S+f,D)
        q,b=divmod(S+M//f,D)
        if a or b or gcd(p*q,X)>1 or not isprime(p) or not isprime(q): continue
        assert 2*X*p*q-S*(p+1)*(q+1)==D
        out.append((p,q))
    return M,out
assert pair_steps(1155)==(5322276,[(547,1291)])
assert pair_steps(1365)==(7340004,[(67,1451),(83,283)])
for y in (815634435,1365*67*1451,1365*83*283):
    M,steps=pair_steps(y)
    assert not steps
    print('named endpoint has no further two-distinct-singleton step',y,'pair integer',M)
