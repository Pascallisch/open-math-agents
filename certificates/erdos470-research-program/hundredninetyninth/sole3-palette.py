"""Exact upper envelope on shifted smooth primes and 5000-palette certificate."""
from collections import Counter
from fractions import Fraction as F
from math import prod,isqrt
from pathlib import Path
import json,sys

def smallprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def prime_superset(n):
    if n<2:return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0:return n==q
    d=n-1;r=0
    while d%2==0:d//=2;r+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        a%=n
        if not a:continue
        y=pow(a,d,n)
        if y in (1,n-1):continue
        for _ in range(r-1):
            y=y*y%n
            if y==n-1:break
        else:return False
    return True

A,B=31,22
R=3*(F(1,2**(A-1))+F(1,3**B))
rectangle=sorted({p for a in range(1,A) for b in range(B)
                   if prime_superset(p:=2**a*3**b-1)})
small=sorted(p for p in range(3,5001,2) if smallprime(p)
             and any(2**a*3**b==p+1 for a in range(1,13) for b in range(9)))
assert [p for p in rectangle if p<=5000]==small and len(small)==21

def tail(lo):
    return prod((F(p+1,p) for p in rectangle if p>lo),start=F(1,1-R))

def low_fold():
    assert F(2304,1155)*tail(1151)<2
    rows=[]
    for p in (431,647,863,971,1151):
        K=1155*p; ps=(3,5,7,11,p);sigma=prod(q+1 for q in ps);s=sigma-K
        ds=[1]
        for q in ps:ds += [q*v for v in ds]
        bits=1
        for v in ds:
            if v<K:bits|=bits<<v
        packed=bits.to_bytes((s+8)//8,'little')
        available=lambda j: (packed[j//8]>>(j%8))&1
        holes=[j for j in range(s//2+1) if not available(j)]
        g=holes[-1]+1
        assert g<=4607 and all(j%6 for j in holes)
        assert all(v-u>1 for u,v in zip(holes,holes[1:]))
        # Reflection, plus the central gap itself, give max gap 2.
        assert all(available(j) for j in (s//2-1,s//2,s//2+1))
        assert all(available(j) for j in range(g,s//2+1))
        assert F(1149,1155)*K-2*g+1>F(24,25)*K
        assert 2*K-sigma>=282 and K+1<2**21
        rows.append((p,K,2*K-sigma,g,holes))
    print('seed fold profiles:',rows,flush=True)

def certify(n,e,P):
    assert 0<e<n
    ds=[1]
    for p in P:ds += [v*p for v in ds if v*p<=e]
    ds.sort()
    bits=1
    z=0
    for d in ds:
        if d>=100000 or bits.bit_length()>=262144:break
        bits|=bits<<d
        z+=1
    if e<bits.bit_length() and bits>>e&1:return 'direct'
    packed=bits.to_bytes((bits.bit_length()+7)//8,'little')
    lo=0
    l,h=0,0
    for j in range(bits.bit_length()):
        if not (packed[j//8]>>(j%8)&1):lo=j+1
        if j-lo>h-l:l,h=lo,j
    if l<=e<=h:return 'range'
    for d in ds[z:]:
        if d>h-l+1:break
        h+=d
        if l<=e<=h:return 'extend'
    raise AssertionError((n,e,P,l,h))

def census():
    suff=[tail(5000)]*(len(small)+1)
    assert suff[-1]<F(1201,1200)
    for i in range(len(small)-1,-1,-1):
        p=small[i];suff[i]=suff[i+1]*F(p+1,p)
    survivors=[];core_counts=Counter();max_log=0;visits=0
    def dfs(i,n,s,mask,ps):
        nonlocal visits,max_log
        visits+=1
        if s>=2*n:
            kind='perfect' if s==2*n else certify(n,s-2*n,ps)
            core_counts[kind]+=1
            max_log=max(max_log,len(str(n)))
            return
        frac=suff[i]
        if s*frac.numerator<=2*n*frac.denominator:return
        if i==len(small):
            survivors.append(mask);return
        p=small[i]
        dfs(i+1,n*p,s*(p+1),mask|(1<<i),ps+(p,))
        dfs(i+1,n,s,mask,ps)
    dfs(0,1,1,0,())
    assert visits==8881 and len(survivors)==1990
    assert core_counts=={'direct':30,'extend':1195}
    print('prime palette:',small,flush=True)
    print('visits',visits,'cores',dict(core_counts),'max core digits',max_log,'surviving masks',len(survivors),flush=True)
    Path(__file__).with_name('sole3-small-support-masks.json').write_text(json.dumps(
        {'palette':small,'mask_convention':'bit i signifies palette[i]',
         'remaining_deficient_masks':sorted(survivors)},separators=(',',':'))+'\n')

if __name__=='__main__':
    low_fold()
    if '--fold-only' not in sys.argv:census()
