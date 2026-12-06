"""Independent literal small-N control and exact factor-root wide endpoint check."""
from array import array
from math import gcd,isqrt
from pathlib import Path

def factor(n):
    z={}
    for p in range(3,isqrt(n)+1,2):
        if p*p>n:
            break
        a=0
        while n%p==0:
            n//=p
            a+=1
        if a:
            z[p]=a
    if n>1:
        z[n]=1
    return z

L=500_000
S=array('I',[0])*(L+1)
for t in range(1,L+1,2):
    for n in range(t,L+1,2*t):
        S[n]+=t
singletons=[]
largest_powered=[]
for n in range(1,L+1,2):
    if S[n]-2*n!=6:
        continue
    odd=[(p,a) for p,a in factor(n).items() if a%2]
    if len(odd)!=3 or odd[0][1]!=1 or odd[1][1]!=1:
        continue
    if odd[2][1]==1:
        singletons.append(n)
    else:
        largest_powered.append(n)
assert singletons==[8925,32445] and all(n%5==0 for n in singletons+largest_powered)
print('literal small N <=',L,'singletons',singletons,'largest powered',largest_powered)

def sigma_square(m):
    s=1
    for p,a in factor(m).items():
        s*=(p**(2*a+1)-1)//(p-1)
    return s

w=[]
for line in Path('e6-1e8.out').read_text().splitlines():
    assert not line.startswith(('OPEN','HIT')),line
    if line.startswith('WIDE '):
        _,m,p=line.split()
        w.append((int(m),int(p)))
assert len(w)==len(set(w))==6
lines=Path('e6-wide.out').read_text().splitlines()
assert len(lines)==len(w)+1
count=0
for (m,p),line in zip(w,lines):
    s=sigma_square(m)
    d=2*m*m-s
    A=s*(p+1)
    c=d*p-s
    g=gcd(A,c)
    assert d>0 and c>0 and 6%g==0
    a,b=A//g,c//g
    T=a*a+b*(a-6//g)
    lo=max(p+1,a//b+1)|1
    hi=(a+isqrt(T-1))//b
    num=(hi-lo)//2+1
    assert line==f'wide {m} {p} odd_interval {lo} {hi} positions {num} integral 0'
    count+=num
assert lines[-1]==f'TOTAL windows={len(w)} positions={count} integral=0 open=0'
print('independent exact wide bounds and odd-position counts',len(w),count)

count=0
powerwide=[]
for line in Path('e6-powered-1e8.out').read_text().splitlines():
    assert not line.startswith(('OPEN','HIT')),line
    if not line.startswith('WIDE_DONE '):
        assert line.startswith('SUMMARY ')
        for key in ('p_open=0','q_open=0','hits_or_controls=0'):
            assert key in line.split()
        continue
    _,m,p,L0,H0,n=line.split()
    m,p,L0,H0,n=map(int,(m,p,L0,H0,n))
    powerwide.append((m,p))
    B=m*m*p
    s=sigma_square(m)*(p+1)
    d=2*B-s
    g=gcd(2*B,s)
    assert d>0 and 6%g==0
    t=d-5*g
    disc=t*t-4*g*(7*g+s-6)
    z=isqrt(disc)
    # Integer quadratic interval: floor(sqrt(disc)) is enough at both ends.
    aa=(t-z+2*g-1)//(2*g)
    bb=(t+z)//(2*g)
    lo=max(p+2,s//d+1,aa)|1
    hi=min(isqrt((s+5)//g)-2,(2*s-1)//d,bb)
    assert (lo,hi,(hi-lo)//2+1)==(L0,H0,n)
    count+=n
assert powerwide==w and count==185161306
print('independent powered wide bounds from quadratic roots',len(powerwide),count)
