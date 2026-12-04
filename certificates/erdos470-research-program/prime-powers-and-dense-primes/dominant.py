"""Reconstruct the smaller cofactor from each possible dominant repeated prime power."""
from collections import Counter
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from sympy import factorint,primerange,isprime
import json,sys
root=Path(__file__).resolve().parent
short_primes=list(primerange(3,250))

def allowed(x):
    return gcd(x,2*3*5*7*11*29)==1 and x%(13*17)!=0

def exact_sigma(h,expected,counts):
    # For odd h, sigma(h) is odd precisely when h is a square.
    if bool(expected%2) != (isqrt(h)**2==h):
        counts['parity']+=1
        return False
    if gcd(h,expected)!=1:
        counts['noncoprime']+=1
        return False
    rest=h; target=expected
    for p in short_primes:
        if p*p>rest: break
        if rest%p:continue
        s=1
        while rest%p==0:
            rest//=p; s=p*s+1
        if target%s:
            counts['impossible_small_factor']+=1
            return False
        target//=s
    if rest==1:return target==1
    if target<rest+1:
        counts['below_minimum']+=1
        return False
    if isprime(rest):
        counts['prime_remainder']+=1
        return target==rest+1
    factors=factorint(rest)
    assert prod(int(p)**e for p,e in factors.items())==rest and all(isprime(p) for p in factors)
    counts['complete_factorizations']+=1
    return target==prod((int(p)**(e+1)-1)//(int(p)-1) for p,e in factors.items())

def check(p,power,sig,target,counts,digest,menu=True):
    R=4 if p%4==1 else 2
    num=R*sig+target*p
    v=R*power+target*(p-1)
    if num%5 or v%4:return None
    h=num//5;s=v//4
    if h<=0 or h>power or (menu and not allowed(h*p)) or h%p==0:return None
    counts['reconstructions']+=1
    digest.update(f'{p},{power},{h},{s},{target}\n'.encode())
    if exact_sigma(h,s,counts):
        return dict(p=p,power=power,cofactor=h,sigma_cofactor=s,target=target,X=h*power)

def main():
    # Plant two genuine divisor sums for auxiliary offsets and bypass only the
    # small-prime support restriction. They exercise both possible R values.
    for h,p,a in ((7,11,2),(721,13,3)):
        sigma_h=sum(v for v in range(1,h+1) if h%v==0)
        power=p**a; sig=(p*power-1)//(p-1)
        target=5*h*power-4*sigma_h*sig
        hit=check(p,power,sig,target,Counter(),sha256(),menu=False)
        assert hit and hit['cofactor']==h and hit['sigma_cofactor']==sigma_h
    counts={1:Counter(),-5:Counter()}
    digest={t:sha256() for t in counts};sources=Counter();hits=[]
    for p in map(int,primerange(13,1000001)):
        if not allowed(p):continue
        a=2;power=p*p;sig=power+p+1
        while power<=10**18:
            sources[a]+=1
            for t in counts:
                hit=check(p,power,sig,t,counts[t],digest[t])
                if hit:
                    hits.append(hit)
                    (root/'ALERT-dominant.json').write_text(json.dumps(hits)+'\n')
                    if t==-5:raise RuntimeError(hit)
            a+=1;power*=p;sig=sig*p+1
    # Every p^a <= 10^18 with a>=3 has p<=10^6; squares separately use p<=10^6.
    print(json.dumps(dict(square_prime_cap=10**6,power_cap=10**18,sources=sources,counts=counts,
                          sha256={t:h.hexdigest() for t,h in digest.items()},hits=hits),sort_keys=True))
if __name__=='__main__':main()
