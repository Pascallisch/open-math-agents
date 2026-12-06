"""Executable small exact controls for the fixed-(odd output part, excess) search."""
from math import isqrt

def prime(p):
    return p>=2 and all(p%a for a in range(2,isqrt(p)+1))
def primes(n,start=3):
    return (p for p in range(start+(start%2==0),n+1,2) if prime(p))
def factorial_support(s):
    om=w=0
    for p in primes(s):
        if s%p:continue
        w+=1
        while s%p==0:s//=p;om+=1
        if s==1:break
    assert s==1
    return om,w
def oddpart(s):return s//(s&-s)

def exact_search(S,E):
    om,w=factorial_support(S)
    if E%4!=2:k=om
    elif E//2!=S:
        limit=S*(S+E//2)
        k=om+sum(prime((1<<j)-1) for j in range(2,(limit+1).bit_length()))
    else:
        z=0
        while (1<<z)-z-2<=om:z+=1
        k=om+w+z-1
    amax=1
    for a in range(2,S.bit_length()+8):
        if a%2==0 and 3**a<=S or a%2 and 3**(a-1)<=S*(a+1):
            amax=a
    assert 3**(S.bit_length()+5)>S*(S.bit_length()+7)
    counts=0; hits=set()
    def visit(H,s,previous,k):
        nonlocal counts
        counts+=1
        e=s-2*H
        if e==E and oddpart(s)==S:
            hits.add(H)
        if k==0 or e==0:return # Perfect prefixes cannot lead to weirdness.
        if e>0:
            cap=E//e
        else:
            cap=1+(2*k*H)//(-e)
        for p in primes(cap,previous+1):
            pa=1; sp=1
            for a in range(1,amax+1):
                pa*=p;sp+=pa
                if S%oddpart(s*sp)==0:
                    visit(H*pa,s*sp,p,k-1)
    visit(1,1,2,k)
    weird=[]
    for n in sorted(hits):
        vals=1
        for d in range(1,min(E,n-1)+1,2):
            if n%d==0:vals|=vals<<d
        if not (vals>>E)&1:weird.append(n)
    return k,counts,sorted(hits),weird

for S,E in ((1,2),(3,6),(5,10),(7,14),(15,30),(27,18),(279,6),(273,546)):
    k,v,h,w=exact_search(S,E)
    assert not w,('CHECK WEIRD',S,E,w)
    print('S,E',S,E,'rank cap',k,'visited',v,'exact hits outside perfect subtrees',h)
