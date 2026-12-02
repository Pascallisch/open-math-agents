"""Independently enumerate every possible large-r case and verify all prime factors with Lucas proofs."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
import json
from math import gcd,isqrt,prod
from pathlib import Path
A=16588800;B=16588957

def primes(n):
    keep=bytearray([1])*(n+1);keep[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if keep[i]:keep[i*i::i]=bytes((n-i*i)//i+1)
    return [i for i,flag in enumerate(keep) if flag]

def interval(lo,hi,small):
    if hi<lo:return
    keep=bytearray([1])*(hi-lo+1)
    for t in small:
        if t*t>hi:break
        i=max(t*t,(lo+t-1)//t*t)
        if i<=hi:keep[i-lo::t]=bytes((hi-i)//t+1)
    for i,x in enumerate(keep):
        if x:yield lo+i

def upper(h,g,threshold):
    def possible(q):
        return (g*q-h)*(threshold-1)<2*h*(q+1)
    a=0;b=1
    while possible(b):b*=2
    while b-a>1:
        m=(a+b)//2
        if possible(m):a=m
        else:b=m
    return a

def divisors(n,record,proven):
    f=[(int(p),int(e)) for p,e in record]
    assert f and len({p for p,e in f})==len(f)
    assert all(2<=p<=n and 0<e<=n.bit_length() and proven(p) for p,e in f)
    assert prod(p**e for p,e in f)==n
    vals=[1]
    for t,e in f:vals=[d*t**i for d in vals for i in range(e+1)]
    return vals

def roots(q,b,d,threshold,divs):
    K=b*(b+d)-d
    for x in divs:
        assert K%x==0
        if x*x>=K or (b+x)%d or (b+K//x)%d:continue
        r,s=(b+x)//d,(b+K//x)//d
        if q<r<s and r>=threshold and r%2 and s%2:yield r,s

def verify(path):
    rec=json.loads(path.read_text());assert rec['quantity']=='largest permitted r'
    R=10**rec['exponent'];assert R==rec['threshold'] and R>=10**10
    @lru_cache(None)
    def proven(p):
        if p<1000:return p>=2 and all(p%a for a in range(2,isqrt(p)+1))
        witness,fac=rec['proofs'][str(p)]
        f=[(int(q),int(e)) for q,e in fac]
        assert f and len({q for q,e in f})==len(f)
        assert all(2<=q<p and 0<e<=p.bit_length() and proven(q) for q,e in f)
        assert prod(q**e for q,e in f)==p-1
        assert 1<witness<p and pow(witness,p-1,p)==1
        assert all(gcd(pow(witness,(p-1)//q,p)-1,p)==1 for q,e in f)
        return True
    sample=[x for x in range(1,85*62-23+1) if (85*62-23)%x==0]
    assert list(roots(3,62,23,5,sample))==[(5,7)] and list(roots(3,62,23,6,sample))==[]
    pp=primes(500000);ss=primes(80000);seen=set();ct=Counter()
    assert 16588800*500001**4<16588957*500000**4 and 16588800//157==105661
    assert not any(105661<p<105667 for p in pp)
    for p in pp:
        if p<105667 or gcd(B,p+1)!=1:continue
        h=A*(p+1);g=B*p-h;assert (R-1)*g>2*h
        lo=max(h//g+1,p+1);hi=upper(h,g,R)
        if hi<lo:continue
        assert isqrt(hi)<=ss[-1];ct['p windows']+=1;ct['q integers']+=hi-lo+1
        for l in range(lo,hi+1,65000):
            for q in interval(l,min(l+64999,hi),ss):
                if gcd(B,q+1)>1:continue
                ct['eligible pairs']+=1
                b=h*(q+1);d=g*q-h
                if gcd(b,d)>1:continue
                K=b*(b+d)-d;lower=max(1,d*max(R,q+1)-b)
                x0=lower+(d-b-lower)%(2*d)
                if x0*x0>=K:continue
                key=f'{p} {q}'
                ds=divisors(K,rec['pairs'][key],proven);seen.add(key);ct['factorizations']+=1;ct['divisors']+=len(ds)
                for r,s in roots(q,b,d,R,ds):raise RuntimeError(('ordered odd roots',p,q,r,s))
    assert seen==set(rec['pairs'])
    print('r less than',R,'counts',dict(ct),'Lucas proof nodes',len(rec['proofs']),'ordered odd completions 0',flush=True)
if __name__=='__main__':
    assert __debug__
    ap=ArgumentParser(description=__doc__);ap.add_argument('cert',type=Path);v=ap.parse_args();verify(v.cert)
