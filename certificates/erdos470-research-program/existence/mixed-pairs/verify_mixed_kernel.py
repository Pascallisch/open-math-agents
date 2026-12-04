"""Independent stdlib-only replay of the 499-singleton sieve and eight-square search."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd,isqrt,prod
import json

@lru_cache(maxsize=None)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

@lru_cache(maxsize=None)
def divisors_prime(n):
    ans=[]
    d=2
    while d*d<=n:
        if n%d==0:
            ans.append(d)
            while n%d==0:n//=d
        d+=1 if d==2 else 2
    if n>1:ans.append(n)
    return tuple(ans)

def odd_splits(v,K):
    return all(p==2 or pow(-11*K,(p-1)//2,p)==1 for p in divisors_prime(v))

def rempart(a,b,r,t):
    h=3**a*5**b*r*t
    s=(3**(a+1)-1)//2*((5**(b+1)-1)//4)*(r+1)*(t+1)
    K=(3 if a%2 else 1)*r*t
    if gcd(s,11*h)!=1 or s>=2*h or not odd_splits(s,K):return None
    two=s&-s
    # The remaining cofactor is a square with odd root.  Since the product
    # of fresh squared-prime divisor sums is odd, v₂(2N+22)=v₂(s).
    if not any((K*z*z+11)%two==two//2 for z in range(1,two,2)):return None
    return h,s,K

def search(k,h0,s0,K):
    st=Counter()
    def visit(h,s,last,left):
        if s>=2*h:return
        d=2*h-s
        if left==1:
            st['terminal_prefixes']+=1
            q=2*h//d
            if q<=last:return
            E=s*(q*q+q+1)-2*h*q*q
            if E==22 and prime(q) and h%q:
                raise RuntimeError(('candidate',h*q*q,2*h*q*q+E,q))
            return
        # Bernoulli plus the limiting prime index bounds every next prime.
        bound=(2*h*left-1)//d
        lo=1;hi=bound+1
        while hi-lo>1:
            x=(lo+hi)//2
            if s*x**left>2*h*(x-1)**left:lo=x
            else:hi=x
        st['max_nonterminal']=max(st['max_nonterminal'],lo)
        for p in range(last+1+(5-(last+1))%6,lo+1,6):
            if not prime(p) or h%p==0 or s%p==0:continue
            u=p*p+p+1
            if gcd(h,u)>1 or not odd_splits(u,K):continue
            st['prefixes']+=1
            visit(h*p*p,s*u,p,left-1)
    visit(h0,s0,22,k)
    return st

def main():
    primes=tuple(p for p in range(23,500) if prime(p) and p%3==1 and (p+1)%5 and (p+1)%11)
    results=[]
    for a,b in ((2,2),(2,6),(5,2)):
        found=[]
        for r,t in combinations(primes,2):
            row=rempart(a,b,r,t)
            if row:found.append(dict(pair=[r,t],counts=search(8,*row)))
        results.append(dict(seed=[a,b],pairs=found))
    assert [([v['pair'] for v in z['pairs']]) for z in results]==[[[127,331]],[[127,331],[211,271]],[[97,367]]]
    # Independently check the positive, mixed-kernel arithmetic control.
    h=225*37*61;s=403*38*62;p=23;q=29;K=37*61;w=15
    E=s*(p*p+p+1)*(q*q+q+1)-2*h*(p*q)**2
    assert E==5472092434 and ((K*w*p*q)**2+K*(E//2))%(s//(s&-s))==0
    v=s&-s
    assert (K*(w*p*q)**2+E//2)%v==v//2
    print(json.dumps(dict(candidate_pair_count=len(primes)*(len(primes)-1)//2,rows=results,control=[h,p,q,E])))

if __name__=='__main__':main()
