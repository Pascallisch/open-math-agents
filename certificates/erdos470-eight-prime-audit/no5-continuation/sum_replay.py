"""Independently replay a p or a short list of p using the progression for r+s+1."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd,isqrt,prod
from flint import fmpz
from sympy import primerange

M=3*7*11*17*19*23*29
S=4*8*12*18*20*24*30
def two(b,d,q,counts):
    a=b+d
    if gcd(a,b)!=1:return
    target=a*b-d
    low=max(q+1,b//d+1)
    if (d*low-b)**2 >= target:return
    width=max(1,isqrt(target//d**3))
    if width>1500:
        factors=fmpz(target).factor()
        assert all(t.is_prime() for t,e in factors)
        assert prod(int(t)**e for t,e in factors)==target
        divs=[1]
        for t,e in factors:
            divs=[u*int(t)**i for u in divs for i in range(e+1)]
        counts['factorizations']+=1
        for u in divs:
            if u*u>=target or (u+b)%d or (target//u+b)%d:continue
            r,s=(u+b)//d,(target//u+b)//d
            if q<r<s and r%2 and s%2:yield r,s
        return
    h=low+width
    for r in range(low|1,h,2):
        s,rem=divmod(b*(r+1)-1,d*r-b)
        if not rem and s>r and s%2:yield r,s
    tmin=2*h+1
    tmax=(d*h*(h+1)-1)//(d*h-b)
    if tmax<tmin:return
    mod=4*d
    residue=pow(a,-1,mod)
    for t in range(tmin+(residue-tmin)%mod,tmax+1,mod):
        counts['sum residues']+=1
        u,rem=divmod(b*t-1,d)
        assert not rem
        disc=(t-1)**2-4*u
        if disc<=0:continue
        root=isqrt(disc)
        if root*root!=disc or (t-1-root)%2:continue
        r,s=(t-1-root)//2,(t-1+root)//2
        if h<=r<s and r%2 and s%2:yield r,s

def controls():
    # A sum-progression hit, a direct-division hit, and a verified-factorization hit.
    for b,d,q,known in [(62,23,3,(5,7)),(20,1,3,(21,439)),(1600,1,3,(1601,2563199))]:
        counts=Counter()
        found=sorted(two(b,d,q,counts))
        brute=[]
        target=b*(b+d)-d
        for r in range(max(q+1,b//d+1)|1,(b+isqrt(target))//d+1,2):
            s,k=divmod(b*(r+1)-1,d*r-b)
            if not k and s>r and s%2:
                brute.append((r,s))
        assert found==brute and known in found
        if b==62:assert counts['sum residues']
        if b==1600:assert counts['factorizations']

def run(firsts):
    total=Counter()
    for p in firsts:
        m=M*p; w=S*(p+1)
        if gcd(2*m,w)!=6:continue
        low=max(p,w//(2*m-w))+1
        hi=low
        while w*(hi+1)**3>2*m*hi**3:hi*=2
        l,h=low,hi
        while l<h:
            mid=(l+h+1)//2
            if w*(mid+1)**3>2*m*mid**3:l=mid
            else:h=mid-1
        counts=Counter()
        for q in primerange(low,l+1):
            if gcd(q+1,M//3)!=1: continue
            a=m*q//3;b=w*(q+1)//6; d=a-b
            assert d>0
            counts['prime pairs']+=1
            for r,s in two(b,d,q,counts):
                assert S*(p+1)*(q+1)*(r+1)*(s+1)==2*M*p*q*r*s+6
                print('Odd integer completion',p,q,r,s,flush=True)
                if fmpz(r).is_prime() and fmpz(s).is_prime():raise AssertionError('prime completion')
        print(p,dict(counts),flush=True);total+=counts
    print('Total',dict(total),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('pmin',type=int)
    parser.add_argument('pmax',type=int)
    args=parser.parse_args()
    assert 112000<=args.pmin<=args.pmax<120000
    controls()
    run(primerange(args.pmin,args.pmax+1))
