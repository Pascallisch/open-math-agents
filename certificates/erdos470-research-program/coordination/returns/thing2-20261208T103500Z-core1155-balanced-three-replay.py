# Signed: Thing 2. Constructive literal certificate, exact Python stdlib.
from math import prod,isqrt
C=1155;H=1146
D=[d for d in range(1,C) if C%d==0];B={0:()}
for d in D:
    for z,T in list(B.items()):
        if z+d not in B:B[z+d]=T+(d,)
assert [i for i in range(1150) if i not in B]==[2,1147]
def choose(t,d,L,U,cap,include_low=True):
    if include_low:
        for j in (0,1):
            if L<=t-j*d<=U:return j
    a=max(3,-((U-t)//d));b=min(cap,(t-L)//d)
    return a if a<=b else None
def enlarge(func,A,p):
    assert 2*p<=A-2
    def rep(t):
        if t<=1:return func(t)
        j=choose(t,p,3,A,A)
        assert j is not None
        return func(t-p*j)+tuple(p*x for x in func(j))
    return rep,A*(p+1)
def layered(func,A,P,ps,heights):
    r,q,s=ps
    k0=(P+99)//100+8; k1=2*A-k0; delta=q-r
    def bounds(k):
        u0=max(3,k-A);u1=min(A,k-3)
        return r*k+delta*u0+3,r*k+delta*u1+A
    L=bounds(k0)[0]; U=bounds(k1)[1]
    assert 50*L<P*P and U==A*(1+r+q)-r*k0
    assert A-3+delta*(k0-6)>=q
    def seed(z):
        lo,hi=k0,k1
        while lo<hi:
            mid=(lo+hi+1)//2
            if bounds(mid)[0]<=z:lo=mid
            else:hi=mid-1
        k=lo
        u=max(3,k-A,-((A-z+r*k)//delta)); v=k-u; w=z-q*u-r*v
        assert all(3<=j<=A for j in (w,u,v))
        return func(w)+tuple(q*x for x in func(u))+tuple(r*x for x in func(v))
    from itertools import product
    cap=[1,1,1]
    rows=[s,r*q,r*s,q*s,r*q*s]
    for i,limit in enumerate(heights):
        for h in range(2,limit+1):
            cap[i]=h
            for exps in sorted(product(*(range(j+1) for j in cap)),key=sum):
                if exps[i]==h: rows.append(prod(p**e for p,e in zip(ps,exps)))
    ends=[]
    for d in rows:
        assert U-L>=2*d
        ends.append((d,U)); U+=A*d
    def rep(t):
        out=[]
        for d,u in reversed(ends):
            j=choose(t,d,L,u,A)
            assert j is not None
            t-=d*j; out.extend(d*x for x in func(j))
        return tuple(out)+seed(t)
    return rep,L,U

core=(3,5,7,11,547,1291)
P=prod(core)
cases=(((811556267,812371919,817265707),(1,1,1)),
       ((811556267,812372321,823075577),(2,1,1)))
prime=lambda p: p>1 and all(p%d for d in range(2,isqrt(p)+1))
assert all(map(prime,core))
f,A=enlarge(B.__getitem__,H,547);f,A=enlarge(f,A,1291)
 
assert prod(p+1 for p in core)==2*P-6
for ps,heights in cases:
    assert all(map(prime,ps))
    assert ps[0]>A-2 and 20*ps[0]>=19*P
    exps=(1,)*len(core)+heights
    pairs=tuple(zip(core+ps,exps))
    geom=lambda p,a: (p**(a+1)-1)//(p-1)
    n=prod(p**a for p,a in pairs)
    sigma=prod(geom(p,a) for p,a in pairs)
    E=sigma-2*n
    assert E>0 and all(sigma//geom(p,a)*geom(p,a-1)<2*n//p for p,a in pairs)
    rep,L,U=layered(f,A,P,ps,heights)
    assert L<=E<=U
    V=rep(E)
    assert len(V)==len(set(V)) and sum(V)==E and all(n%d==0 and 0<d<n for d in V)
    print('heights', heights, 'N',n,'E',E,'literal divisors',len(V))
