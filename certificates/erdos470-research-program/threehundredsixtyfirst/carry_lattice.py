"""Exact all-height h-lattice test for a fixed odd core and coprime extender."""
from functools import lru_cache
from math import gcd,isqrt
from collections import deque

def divisors(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(lo)|{n//d for d in lo})

def sums(coins):
    bit=1
    for d in coins:bit|=bit<<d
    return bit

def lattice(step,start,stop):
    if start>stop:return 0
    width=(stop-start)//step+1
    return (((1<<(step*width))-1)//((1<<step)-1))<<start

def verdict(A,h,p):
    assert A>1 and gcd(A,p)==1 and h>=1
    assert p>=2 and all(p%d for d in range(2,isqrt(p)+1)), 'A fresh prime is required'
    D=divisors(A)[:-1]
    S0=sum(D)
    M=S0+A
    assert gcd(A,M)%h==0
    P=sums(D)
    F=P | (P<<A)
    C=M//(p-1)
    # rows[digit][old carry] = mask of output carries.
    rows=[]
    for d in range(p):
        v=[]
        for i in range(C+1):
            row=0
            for j in range(C+1):
                x=d+p*j-i
                if x>=0 and (F>>x)&1:row|=1<<j
            v.append(row)
        rows.append(v)
    inv=pow(p,-1,h) if h>1 else 0
    @lru_cache(None)
    def covered(mask):
        bits=0
        while mask:
            k=mask&-mask;mask-=k
            bits|=P<<(k.bit_length()-1)
        return bits
    root=(1,0,0,0)
    reached={root}
    Q=deque([(root,0,0,1)])
    while Q:
        (mask,res,cap,cmp),height,low,radix=Q.popleft()
        missing=lattice(h,res,S0+cap-(cmp>0))&~covered(mask)
        if missing:
            v=(missing&-missing).bit_length()-1
            X=v*radix+low
            assert X%h==0
            assert X<=(S0*radix+M*(radix-1)//(p-1))
            return False,len(reached),C,(height,X)
        cap1,capd=divmod(M+cap,p)
        for d in range(p):
            nxt=0
            left=mask
            while left:
                k=left&-left;left-=k
                nxt|=rows[d][k.bit_length()-1]
            cmp1=(d>capd)-(d<capd) if d!=capd else cmp
            state=(nxt,((res-d)*inv)%h,cap1,cmp1)
            if state not in reached:
                reached.add(state)
                Q.append((state,height+1,low+d*radix,radix*p))
    return True,len(reached),C,None

def physical(A,p,u):
    D=divisors(A*p**u)[:-1]
    return sums(D),sum(D)

if __name__=='__main__':
    valid=0;failed=0
    for A,h,p in ((315,3,157),(1155,3,577),(1989,117,19),(7155,135,47),(135,15,17),
                  (3,1,5),(315,3,223),(315,3,313),(945,9,151),(75,5,37)):
        if A%p==0 or gcd(A,sum(divisors(A)))%h:continue
        yes,size,c,fail=verdict(A,h,p)
        for u in range(2):
            B,T=physical(A,p,u)
            has=B&lattice(h,0,T)==lattice(h,0,T)
            if yes or u<fail[0]:assert has
        if fail is not None:
            k,x=fail
            B,T=physical(A,p,k)
            assert x<=T and (B>>x)&1==0
        print(A,h,p,'complete',yes,'states',size,'carry cap',c,'shortest failure',fail,flush=True)
        valid+=yes;failed+=not yes
    print('positive and negative controls',valid,failed)
