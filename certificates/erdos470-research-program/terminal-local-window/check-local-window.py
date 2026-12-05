"""Independently test local-window criteria against complement graph/bitsets."""
from collections import deque
from math import isqrt
from sympy import primerange

def divisors(n):
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return lo+[n//d for d in lo[::-1] if d*d!=n]

def setup(m):
    ds=divisors(m)
    b=1
    for d in ds[:-1]:b|=b<<d
    s=sum(ds)-m
    B=b.to_bytes((s+8)//8,'little')
    def A(z):
        return 0<=z<=s and bool((B[z//8]>>(z%8))&1)
    def Y(z):
        return A(z) or A(z-m)
    return s,b,A,Y

def first(m,p,s,A,Y):
    S=s+m;D=m-s
    assert D>0 and 2*m>D*p and m%p
    L=S//(p-1)
    q=deque([(0,0)]);seen={0}
    while q:
        u,a=q.popleft()
        if A(u-D): return a
        for v in range(L+1):
            if v not in seen and Y(p*v-u):
                seen.add(v);q.append((v,a+1))
    return None

def predict2(m,p,A):
    k=m-p
    if A(2*k-2) or A(2*k-p-2):return 1
    if A(k-2) and (A(2*k-1) or A(2*k-p-1)):return 2
    return None

def direct(m,p,a):
    n=m*p**a;ds=divisors(n);E=sum(ds)-2*n
    if E<0:return False
    bits=1;mask=(1<<(E+1))-1
    for d in ds[:-1]:
        if d<=E:bits=(bits|bits<<d)&mask
    return bool(bits>>E&1)

count=0
for m in range(2,501):
    if 2*m-sum(divisors(m))!=2: continue
    s,b,A,Y=setup(m)
    for p in primerange(m//2+1,m):
        if m%p==0:continue
        f=predict2(m,p,A)
        assert f==first(m,p,s,A,Y),(m,p,f)
        assert [direct(m,p,a) for a in (1,2)]==[f is not None and a>=f for a in (1,2)]
        count+=1
print("Exact deficiency-two pairs, directly rechecked through exponent two:",count)
for m,p in [(43785*419,58237),(43785*421,35107)]:
    s,b,A,Y=setup(m);D=m-s;T=2*m-D*p
    mask=(1<<(s//2+1))-1
    F=max(1,(mask^(b&mask)).bit_length())
    assert D>=4 and D%2==0 and 0<T<p and p-T//2>=F+D
    r=1 if A(T-D) else 2 if any(A(j) for j in range(T-D,T)) else None
    assert r==first(m,p,s,A,Y)==1
    print("Odd centered control (M,P,D,T,F,first):",m,p,D,T,F,r)
