"""Euclidean floor-sum decisions and explicit witnesses in a two-row rectangle."""
from itertools import product
from math import gcd

def floor_sum(n,m,a,d):
    assert n>=0 and m>=1 and a>=0 and d>=0
    ans=0
    while True:
        ans+=n*(n-1)//2*(a//m)+n*(d//m)
        a%=m; d%=m
        y=a*n+d
        if y<m:return ans
        n,d=divmod(y,m)
        m,a=a,m

def below(n,b,c,stop):
    assert 0<=stop<=b
    return n-(floor_sum(n,b,c,b-stop)-floor_sum(n,b,c,0))

def closed(n,b,c,L,R):
    if L<=R:return below(n,b,c,R+1)-below(n,b,c,L)
    return n-below(n,b,c,L)+below(n,b,c,R+1)

def least(b,c,k):
    lo,hi=1,b-1
    while lo<hi:
        m=(lo+hi)//2
        if below(k+1,b,c,m+1)>1:hi=m
        else:lo=m+1
    return lo,lo*pow(c,-1,b)%b

def gap_hist(b,c,k):
    assert b>=2 and gcd(b,c)==1 and 0<=k<b
    if k==0:return {b:1}
    c%=b
    u,P=least(b,c,k)
    v,Q=least(b,b-c,k)
    n=k+1
    assert 1<=P<=k and 1<=Q<=k and P+Q>=n
    out={}
    for g,r in ((u,n-P),(v,n-Q),(u+v,P+Q-n)):
        if r:out[g]=out.get(g,0)+r
    assert sum(out.values())==n and sum(g*r for g,r in out.items())==b
    return out

def rectangle(t,L,b,c,B,G):
    """Give (z,i,j) or None for [0,L]+b[0,B]+c[0,G]."""
    assert t>=0 and min(b,c)>0 and min(L,B,G)>=0 and gcd(b,c)==1
    left=max(0,(t-b*B-L+c-1)//c)
    right=min(G,t//c)
    if left>right:return None
    if L>=b-1:
        j=left
    else:
        s=(t-c*left)%b
        a=(s-L)%b
        n=min(right-left+1,b)
        if not closed(n,b,c,a,s):return None
        lo,hi=1,n
        while lo<hi:
            m=(lo+hi)//2
            if closed(m,b,c,a,s):hi=m
            else:lo=m+1
        j=left+lo-1
    i=min(B,(t-c*j)//b);z=t-c*j-b*i
    assert 0<=j<=G and 0<=z<=L and 0<=i<=B and z+b*i+c*j==t
    return z,i,j

if __name__=='__main__':
    square=gap_count=interval_count=band_count=0
    for b in range(2,42):
        for c in range(1,b):
            if gcd(b,c)!=1:continue
            for k in range(b):
                r=sorted(j*c%b for j in range(k+1))
                gaps=[y-x for x,y in zip(r,r[1:]+[r[0]+b])]
                assert gap_hist(b,c,k)=={g:gaps.count(g) for g in set(gaps)}
                gap_count+=1
    for m in range(1,18):
        for n,a,d in product(range(12),range(14),range(13)):
            assert floor_sum(n,m,a,d)==sum((a*i+d)//m for i in range(n))
            square+=1
    for b,c,L,B,G in product(range(1,11),range(1,13),range(5),range(5),range(5)):
        if gcd(b,c)>1:continue
        literal={z+b*i+c*j for z,i,j in product(range(L+1),range(B+1),range(G+1))}
        for t in range(max(literal)+2):
            assert (rectangle(t,L,b,c,B,G) is not None)==(t in literal)
            interval_count+=1
        if b>1:
            W=b*B+L
            for h in range(min(G,b-1)+1):
                if W>=c*(h+1)-1 and max(gap_hist(b,c,h))<=L+1:
                    assert all(t in literal for t in range(c*h,W+c*(G-h)+1))
                    band_count+=1
    curr=2**128+51
    k=curr//3
    assert gap_hist(curr,curr*7+1,k)=={1:k,curr-k:1}
    assert rectangle(100,1,11,13,7,20) is not None
    print(square,'exact floor-sum comparisons')
    print(gap_count,'literal cyclic gap histograms')
    print(interval_count,'literal rectangular target decisions')
    print(band_count,'literal guaranteed complete bands')
    F=(33,55,91,143,455,1365)
    selected=(1,3,13,39,7,21)
    N=15015
    fact=((3,1),(5,1),(7,1),(11,1),(13,1))
    from math import prod
    assert prod(p for p,e in fact)==N
    E=prod(1+p for p,e in fact)-2*N
    assert E==2226==sum(F)+sum(selected) and len(set(F+selected))==len(F+selected)
    assert all(d<N and N%d==0 for d in F+selected)
    assert rectangle(E-sum(F)-3*(1+13+7),3,13,7,3,3)==(1,1,1)
    assert gap_hist(13,7,3)=={1:2,5:1,6:1}
    print('actual N=15015 target',E,'coefficients (4,4,4) on disjoint rows; whole-circle test fails')

    print('128-bit rotation control with known exact gap lengths')
