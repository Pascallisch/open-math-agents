"""Exact conductor independence controls; not a numerical verification of an asymptotic."""
from math import gcd,lcm
def discr(w,k):
    z=3*w*k; s=1;d=2
    while d*d<=z:
        e=0
        while z%d==0:z//=d;e+=1
        if e%2:s*=d
        d+=1
    s*=z; s=-s
    return s if s%4==1 else 4*s
def jacobi(a,n):
    assert n%2 and n>0
    a%=n;t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):t=-t
        a,n=n,a
        if a%4==n%4==3:t=-t
        a%=n
    return t if n==1 else 0
def chi(D,n):
    t=1
    while n%2==0:
        n//=2
        if D%8 in (3,5):t=-t
    return t*jacobi(D,n)
for w,k,D in [(7,1,-84),(7,19,-399),(7,203,-87),(1,5,-15),(1,13,-39),(1,77,-231)]:
    assert discr(w,k)==D
    result=[]
    for d in (3,5,7,13,19,29):
        m=lcm(d,abs(D))
        values=[chi(D,n) for n in range(1,m+1,d) if gcd(n,m)==1]
        assert values.count(1)==values.count(-1)==len(values)//2
        result.append((d,len(values)//2))
    print(w,k,D,result)
assert discr(1,1)==-3 and discr(7,7)==-3
assert (3*1+1)%4!=2 # square E2 has 2σ(H)≡2 (mod4)
print('All tested allowed characters give half density; the exceptional conductors are -3.')
