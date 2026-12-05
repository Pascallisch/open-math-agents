"""Compare the fixed-terminal carry graph with independent proper-divisor DP."""
from collections import deque
from math import isqrt

def divisors(n):
    lo=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return lo+[n//i for i in reversed(lo) if i*i!=n]

def sums(ds):
    bits=1
    for d in ds: bits |= bits<<d
    return bits

def has(bits,z):
    return z>=0 and bool((bits>>z)&1)

def graph(m,p):
    ds=divisors(m)
    S=sum(ds);D=2*m-S
    assert D>0 and m%p
    t=2*m-D*p
    if t<=0: return None
    full=sums(ds);proper=sums([x for x in ds if x<m])
    lo=-(t//(p-1))
    assert D-lo==S//(p-1)
    d={D:0};q=deque([D])
    while q:
        u=q.popleft()
        if has(proper,-u):
            assert 1<=d[u]<=S//(p-1)
            return d[u]
        for v in range(lo,D+1):
            if v not in d and has(full,t-u+p*v):
                d[v]=d[u]+1;q.append(v)
    return None

def direct(m,p,a):
    n=m*p**a;ds=divisors(n);E=sum(ds)-2*n
    if E<0: return False
    bits=1; mask=(1<<(E+1))-1
    for x in ds:
        if x<n and x<=E: bits=(bits|(bits<<x))&mask
    return has(bits,E)

count=0; pairs=0; example_empty=None
for p in [2,3,5,7,11,13]:
    for m in range(1,181):
        if m%p==0: continue
        S=sum(divisors(m));D=2*m-S
        if D<=0 or 2*m<=D*p: continue
        start=graph(m,p)
        for a in range(1,4):
            assert (start is not None and a>=start)==direct(m,p,a),(m,p,a,start)
            count+=1
        pairs+=1
        if start is None and example_empty is None:
            example_empty=(m,p)
assert graph(14,5)==2
assert direct(14,5,1) is False and direct(14,5,2) is True
assert graph(135,7)==1
assert graph(232,31)==4
assert [direct(232,31,a) for a in range(1,5)]==[False,False,False,True]
print(f"{count} exact semiperfect tests on {pairs} deficient-prefix pairs.")
print("Even control 14*5^a first semiperfect at a=2. Odd control 135*7^a first at a=1.")
print("Even control 232*31^a independently first semiperfect at a=4.")
