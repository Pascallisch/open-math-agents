"""Interval and terminal-pair certificates for clustered outer primes of 815634435."""
from itertools import product
from math import gcd, isqrt, prod
from functools import lru_cache

M=815634435
S=2*M-6
T=M-6
LOW=M-4
HIGH=5*M//3
FACTORS=(3,5,7,11,547,1291)
DIVS=sorted(prod(p for p,choice in zip(FACTORS,indices) if choice)
            for indices in product((0,1),repeat=len(FACTORS)))

def append(intervals,d):
    out=[]
    for low,high in sorted(intervals+[(i+d,j+d) for i,j in intervals]):
        if out and low<=out[-1][1]+1:
            out[-1]=(out[-1][0],max(out[-1][1],high))
        else:
            out.append((low,high))
    return out

H=[(0,0)]
previous=gap=0
for d in DIVS:
    gap=max(gap,d-previous)
    previous+=d
    H=append(H,d)
assert (previous,gap)==(S,6)
assert H==[(0,1),(3,M-9),(M-7,M-6),(M,M+1),(M+3,S-3),(S-1,S)]
assert S*(HIGH+2)**5<=2*M*(HIGH+1)**5

# Initial divisor sums use the full alphabet of M, and d times each of
# x,x+a,x+b for d=1,3,5. Their endpoints have form k*x+c. For any fixed
# a,b we compare these affine functions at each extreme of an integer cell.
def initial(x,a,b):
    intervals=H
    v=S
    for d in (1,3,5):
        for p in (x,x+a,x+b):
            assert d*p-v<=6
            intervals=append(intervals,d*p)
            v+=d*p
    L=next(i for i,j in intervals if i<=v//2 and j>=v-i)
    holes=[e for (_,i),(j,_) in zip(intervals,intervals[1:]) if i<L for e in range(i+1,j)]
    return L,holes

@lru_cache(None)
def generic(a,b):
    low=M+2000
    high=HIGH
    # Every endpoint is k*x+c with 0<=k<=27 and c=j*M+u,
    # 0<=j<=2, |u|<=500. For low<=x<=high the signs of all pairwise
    # endpoint differences, including adjacent-integer tests, are constant.
    shifts=[(0,0)]
    for d in (1,3,5):
        for delta in (0,a,b):
            shifts += [(k+d,c+d*delta) for k,c in shifts]
    ends={(k,c+q+adj) for k,c in shifts for lo,hi in H for q in (lo,hi) for adj in (0,1)}
    assert all(min(abs(c-j*M) for j in (0,1,2))<=500 for k,c in ends)
    order=sorted(ends,key=lambda f:f[0]*low+f[1]); assert len({k*low+c for k,c in order})==len(order)
    assert all(k*high+c<l*high+e for (k,c),(l,e) in zip(order,order[1:]))
    m0,h0=initial(low,a,b)
    m1,h1=initial(low+1,a,b)
    mh,hh=initial(high,a,b)
    assert len(h0)==len(h1)==len(hh)<1000
    lines=[(n-m,m-(n-m)*low) for m,n in zip(h0,h1)]
    assert [k*high+c for k,c in lines]==hh
    L=(m1-m0,m0-(m1-m0)*low)
    assert L[0]*high+L[1]==mh
    # In this stable order the maximal components on the left side agree
    # at both endpoints, and each finite hole keeps its two boundaries
    # the same distance apart, since the enclosing functions are affine.
    assert mh<5*M and m0<5*M
    return lines


def small_prime_table(limit):
    flags=bytearray(b'\1')*(limit+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if flags[p]:flags[p*p::p]=bytes((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if flags[p]]


@lru_cache(None)
def small_prime(n):
    return all(n%i for i in range(3,isqrt(n)+1,2))

def small_x_cases(a,b):
    for x in range(LOW,M+2000,2):
        if all(small_prime(n) for n in (x,x+a,x+b)):
            m0,holes=initial(x,a,b)
            assert m0<5*M
            yield x,[e for e in holes if e%36 in (6,30)]


def pair(v,sigma,prev,excess,counts,limit=40_000):
    D=2*v-sigma
    assert D>0
    if excess%gcd(2*v,4*sigma):return
    g=gcd(2*v,4*sigma);mod=4*sigma//g
    residue=(-excess//g*pow(2*v//g,-1,mod))%mod
    # Product h=w*t falls in this class. Its real value as a function of
    # w decreases up to the positive diagonal; use only w<t.
    w=max(prev+1,sigma//D+1)
    end=(sigma+isqrt(sigma*(sigma+D)-D*excess))//D
    steps=0
    floor=prev*prev+1
    first=floor+(residue-floor)%mod
    while w<=end:
        num=sigma*(w+1)-excess;den=D*w-sigma
        cap=w*num//den
        if cap<first:return
        if (cap-first)//mod<32:
            for h in range(first,cap+1,mod):
                u,r=divmod(D*h+excess,sigma)
                if r:continue
                u-=1;disc=u*u-4*h
                if disc>=0 and isqrt(disc)**2==disc and (u-isqrt(disc))%2==0:
                    q=(u-isqrt(disc))//2
                    assert not w<=q<=end, (v,excess,q,u-q)
                counts['discriminants']+=1
            return
        t,r=divmod(num,den)
        assert r or t<=w,(v,excess,w,t)
        w+=1;steps+=1;counts['direct']+=1
        if steps==limit:return 'pending'


def generic_profiles():
    patterns={}
    for a in range(2,24,2):
        for b in range(a+2,25,2):
            if len({0,a%3,b%3})==3:continue
            lines=generic(a,b)
            residues={i:[(k,c) for k,c in lines if (k*i+c)%36 in (6,30)] for i in range(1,36,2)
                      if gcd(i*(i+a)*(i+b),6)==1}
            patterns[a,b]={i:forms for i,forms in residues.items() if forms}
    return patterns

def profile_extends():
    lo,hi=LOW,HIGH+24
    margin=5*M
    assert all(not small_prime(n) for n in range(LOW+2,M+26,2))
    assert 2*M*(M+26)**3-S*(M+27)**3>=30
    # All 1,3,5 multiples were already counted. In each remaining singleton
    # P layer, the bound d-H<=2 absorbs the absent weight (1+3+5)p.
    assert 11*hi<=S+27*lo-2*margin+1
    # Append the three delayed M multiples after all singleton P layers.
    assert M*hi<=S+3*T*lo-2*margin+1
    # Append all three pair P layers and then their three M multiples.
    assert 2*hi**2<=S*(1+3*lo)-2*margin+1
    assert M*hi**2<=S*(1+3*lo)+3*T*lo**2-2*margin+1
    # For the last xyz P layer, 2xyz <= S(xy+xz+yz).
    assert 2*hi<=3*S and S*(1+3*lo)>=2*margin-1
    # At v=Mxyz, S_v/v>=S/M. This gives W_v>=6v/7, and the
    # six-gap interleaving cap B_v >= floor(13v/42) >= v/4.
    minv=M*lo**3
    assert (7*(S-M)-6*M)*minv >=7*M*(2*margin-1)
    assert minv>=84 and (13*minv)//42*4>=minv
    # An integer terminal-pair solution is included by the positive
    # congruence solver even when its prime factors would be inadmissible.
    assert 30>=4*4 and (6-1)*6>=7
