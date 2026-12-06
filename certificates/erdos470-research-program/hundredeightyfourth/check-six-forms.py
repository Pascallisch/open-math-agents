"""Adapt the independently checked 312-power construction replay to six forms."""
T=(-22,-20,-16,14)
def safe(A,p):
    return all((A+t)%p for t in T) and A%p not in (7%p,-1%p)
from math import gcd, isqrt, lcm, prod
L = 312
B = 9*313*17047**4*2159636974787**2
S = prod((p**(e+1)-1)//(p-1) for p,e in [(3,2),(313,1),(17047,4),(2159636974787,2)])
LIMIT = 313**2

def primes(n):
    sieve = bytearray(b'\x01')*(n+1)
    for k in range(2, isqrt(n)+1):
        if sieve[k]:
            sieve[k*k::k] = bytes((n-k*k)//k+1)
    return [k for k in range(2,n+1) if sieve[k]]

def distinct(n):
    res=[]
    for p in SMALL:
        if p*p>n:break
        if n%p==0:
            res.append(p)
            while n%p==0:n//=p
    if n>1:res.append(n)
    return res

def phi(x,p):
    if x==1:return 313%p
    return (pow(x,313,p)-1)*pow(x-1,-1,p)%p

def order(x,p,fs):
    n=p-1
    for q in fs:
        while n%q==0 and pow(x,n//q,p)==1:n//=q
    return n

def two_derivatives(p):
    # Compare logarithmic slopes against the slope 156 at -1.
    for x in range(2,p-1):
        y=phi(x,p)
        if not y:continue
        derivative = ((313*pow(x,312,p)-y)*pow(x-1,-1,p)) % p
        if (x*derivative-156*y)%p: return x
    raise AssertionError(('differential',p))

def residue_proof(p):
    fs = distinct(p-1)
    # At x=1 the pair (1,313) is directly available unless p=313.
    vertical = order(313%p,p,fs) if p!=313 else 1
    target = (2*B-8)*pow(S,-1,p)%p if S%p else None
    terminal_ok = safe(B,p)
    if terminal_ok and target and pow(target,vertical,p)==1:return 'one'
    # Each product g(x)g(y)/g(xy) is vertical. In a finite group inverses are powers.
    for a in range(2,min(p,20)):
        va=phi(a,p)
        if not va:continue
        for b in range(2,min(p,20)):
            vb=phi(b,p);vc=phi(a*b%p,p)
            if not vb or not vc:continue
            vertical=lcm(vertical,order(va*vb*pow(vc,-1,p)%p,p,fs))
            if terminal_ok and target and pow(target,vertical,p)==1:return 'vertical'
    # A nontrivial first coordinate can be needed when zero would be required at X=1.
    for x in range(1,p):
        y=phi(x,p)
        if not y:continue
        ax=B*pow(x,L,p)%p
        if not safe(ax,p):continue
        rhs=(2*ax-8)%p
        if S%p==0:
            if rhs==0:return 'fixed sigma'
        elif rhs:
            ratio=rhs*pow(S*y,-1,p)%p
            if pow(ratio,vertical,p)==1:return 'coset'
    raise AssertionError(('unreached',p,vertical,target))

SMALL=primes(313)
def main():
    results={}
    special={2:16,3:3,13:169}
    for p,m in special.items():
        assert (S-2*B+8)%m==0
        assert ((B-7)//2)*((B+1)//2)%p!=0
        assert all((B+t)%p for t in T)
    for p in primes(LIMIT):
        if p in special:continue
        if p<=625:two_derivatives(p)
        label=residue_proof(p)
        results[label]=results.get(label,0)+1
    print('Six forms at seed:',B,'sigma:',S,'offsets:',T)
    print('Small prime limit inclusive:',LIMIT,'prime count:',len(primes(LIMIT)))
    print('Singular local precisions:',special,'ordinary successful prime certificates:',results)
    # Above the bound the only exceptional tests are at odd primes dividing S.
    factorisation=(2,13,157,95467,84453435623223761,48854911779665276071)
    assert prod(factorisation)==S
    assert all(safe(4,p) for p in factorisation[1:])
    for p in factorisation:
        if p<=LIMIT:continue
        assert gcd(B,p)==1 and pow(4*pow(B,-1,p)%p,(p-1)//gcd(p-1,L),p)==1
        print('Large divisor of sigma passes power test:',p)

if __name__=='__main__':
    main()
