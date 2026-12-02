"""Independent verification with a finite global exponent cap and terminal products."""
from bisect import bisect_left
from functools import cache
from math import gcd,isqrt,prod
from itertools import islice
from collections import Counter
import sys

limit=2000000
tab=bytearray([1])*(limit+1)
tab[:2]=bytes(2)
for i in range(2,isqrt(limit)+1):
    if tab[i]:
        tab[i*i::i]=bytes(len(tab[i*i::i]))
primes=tuple(i for i in range(7,limit+1) if tab[i])

def exponents(m,s,last,left):
    # X=3^a. Once s/m>4/3 any further prime leaves 3^a*m
    # a deficient proper divisor, so X<s/(3s-4m).
    if 3*s>4*m:
        return (s-1)//(3*s-4*m)
    d=4*m-3*s
    assert d>0
    if left==1:
        # A full m*q must exceed 4/3; then X=(sigma(m*q)+12)/integer.
        qmax=(3*s-1)//d
        return s*(qmax+1)+12 if qmax>last else 0
    ans=0
    for i in range(bisect_left(primes,last+1),len(primes)):
        q=primes[i]
        if 3*s*(q+1)**left<=4*m*q**left:return ans
        if gcd(m*q,s*(q+1))==1 and s*(q+1)%9:
            ans=max(ans,exponents(m*q,s*(q+1),q,left-1))
    raise ValueError('prime table ended')

def two(N,S,last,stats):
    D=2*N-S
    low=max(S//D+1,last+1)
    high=(S+isqrt(S*(S+D)-6*D))//D
    if high<low:return
    g=gcd(4*S,2*N)
    if 6%g:return
    mod=4*S//g
    res=-((6//g)*pow(2*N//g,-1,mod))%mod
    def cap(p):return (p*(S*(p+1)-6))//(D*p-S)
    least=cap(high)
    first=least+(res-least)%mod
    while low<=high:
        up=cap(low)
        if up<first:return
        if (up-first)//mod<48:
            for t in range(first,up+1,mod):
                stats['product tests']+=1
                v,rem=divmod(D*t+6,S)
                assert rem==0
                disc=(v-1)**2-4*t
                assert disc<=0 or isqrt(disc)**2!=disc or not low<=(v-1-isqrt(disc))//2<=high, ('check pair',N,S,t)
            return
        q,rem=divmod(S*(low+1)-6,D*low-S)
        stats['direct tests']+=1
        assert rem or q<=low, ('check integer pair',N,S,low,q)
        low+=1

def fixed(N,S,last,left,stats):
    stats['nodes',left]+=1
    assert 2*N>S
    if left==1:
        q,rem=divmod(S-6,2*N-S)
        assert rem or q<=last,('check integer',N,S,q)
        return
    if left==2:
        two(N,S,last,stats)
        return
    D=2*N-S
    i=bisect_left(primes,max(last+1,S//D+1))
    minima=[]
    for idx in range(i,len(primes)):
        p=primes[idx]
        if 6%gcd(2*N*p,(2**(left-1))*S*(p+1))==0:
            minima.append(p)
            if len(minima)==left:break
    if len(minima)!=left:raise ValueError('prime table ended for minima')
    # Independent subtree pruning by the ordered minimum prime list.
    if S*prod(p+1 for p in minima)<=2*N*prod(minima):return
    k=prod(minima[:-1]);j=prod(p+1 for p in minima[:-1]);h=2*N*k-S*j
    if h>0:
        upper=k*(S*j-6)//h
        lower=prod(minima)
        g=gcd(2*N,2**left*S)
        if 6%g:return
        mod=2**left*S//g
        residue=-((6//g)*pow(2*N//g,-1,mod))%mod
        if lower+(residue-lower)%mod>upper:return
    for idx in range(i,len(primes)):
        p=primes[idx]
        if S*(p+1)**left<=2*N*p**left:return
        if 6%gcd(2*N*p,2**(left-1)*S*(p+1))==0:
            fixed(N*p,S*(p+1),p,left-1,stats)
    raise ValueError('prime table ended while enumerating')

def check(k):
    cap=exponents(1,1,5,k)
    st=Counter();x=9;a=2
    while x<=cap:
        fixed(x,(3*x-1)//2,5,k,st)
        a+=1;x*=3
    print('k',k,'upper bound X',cap,'largest a revisited',a-1,'nodes',sum(v for key,v in st.items() if isinstance(key,tuple)),'product tests',st['product tests'],'direct',st['direct tests'],flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for k in range(int(sys.argv[1]),int(sys.argv[-1])+1):check(k)
