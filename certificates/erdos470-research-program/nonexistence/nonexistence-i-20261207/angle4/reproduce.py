from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from sympy import factorint

small_limit = 200000
sieve = bytearray([1])*(small_limit+1)
sieve[0]=sieve[1]=0
for i in range(2,isqrt(small_limit)+1):
    if sieve[i]:
        for j in range(i*i,small_limit+1,i):
            sieve[j]=0
trial_primes = [i for i in range(2,small_limit+1) if sieve[i]]

@lru_cache(maxsize=None)
def proven_prime(n):
    if n<2:
        return False
    if n<=small_limit:
        return bool(sieve[n])
    if n<=small_limit**2:
        for divisor in trial_primes:
            if divisor*divisor>n:
                break
            if n%divisor==0:
                return False
        return True
    predecessor=factorint(n-1)
    assert prod(int(p)**int(k) for p,k in predecessor.items())==n-1
    assert all(proven_prime(int(p)) for p in predecessor)
    for ell in predecessor:
        for witness in range(2,10000):
            if pow(witness,n-1,n)==1 and gcd(pow(witness,(n-1)//int(ell),n)-1,n)==1:
                break
        else:
            raise AssertionError(('no Lucas certificate',n,ell))
    return True

@lru_cache(maxsize=None)
def factors(n):
    f={int(p):int(k) for p,k in factorint(n).items()}
    assert all(proven_prime(p) for p in f) and prod(p**k for p,k in f.items())==n
    return f

def sigma_block(p,v):
    return (p**(v+1)-1)//(p-1)

def analyze(t):
    S=120*t*t-64*t+13; A=(S+1)//2; u=3*S+8
    primes=(u-30*t,u,u+30*t-16)
    if not all(proven_prime(p) for p in primes):
        return None
    T=prod(primes); e=S*prod(p+1 for p in primes)-(S+1)*T
    assert e==2*S-268 and e>0
    Ncap=(2*A*T+e-1)//e
    fa=factors(A); fs=factors(S)
    required=set(fs)|{p for p,k in fa.items() if k%2}
    max_len=1
    while sigma_block(3,max_len)<=Ncap:
        max_len+=1
    @lru_cache(maxsize=None)
    def impossible_order(q):
        if q<=max_len:
            return False
        return not any((q-1)%d==0 for d in range(3,max_len+1,2))
    if any(impossible_order(q) for q in required):
        return ('rough',0)
    @lru_cache(maxsize=None)
    def height_options(p,minimum):
        options=[]; v=minimum+minimum%2
        while sigma_block(p,v)<=Ncap:
            options.append(v)
            v+=2
        return tuple(options)
    def visit(assigned, partial_sigma):
        needs={p:max(0,fa.get(p,0)+partial_sigma.get(p,0)-fs.get(p,0))
               for p in set(fa)|set(partial_sigma)}
        for p in fa:
            needs[p]=max(needs[p],fa[p])
        if any(needs.get(p,0)>v for p,v in assigned.items()):
            return 0
        options=[]
        for p,needed in needs.items():
            if needed and p not in assigned:
                if p in primes:return 0
                vs=height_options(p,needed)
                if not vs:return 0
                options.append((len(vs),-p,p,vs))
        if not options:
            raise AssertionError(('open',t,assigned))
        _,_,p,vs=min(options)
        depth=0
        for v in vs:
            primes_out=factors(sigma_block(p,v))
            if any(impossible_order(q) for q in primes_out):continue
            sigma=partial_sigma.copy();sigma.update(primes_out)
            height=visit({**assigned,p:v},sigma)
            depth=max(depth,height)
        return depth+1
    depth=visit({},Counter())
    return ('branch',depth)

if __name__=='__main__':
    tally=Counter(); most=0
    for t in range(1,10001):
        result=analyze(t)
        if result:
            status,depth=result;most=max(most,depth);tally[status]+=1
            print(t,status,depth,flush=True)
    print('Totals',dict(tally),'maximum branch depth',most)
