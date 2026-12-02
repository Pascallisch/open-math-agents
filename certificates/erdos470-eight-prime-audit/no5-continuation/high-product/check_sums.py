"""Run the native q interval and certify each emitted large-width factorization."""
from argparse import ArgumentParser
from collections import Counter
import hashlib
from pathlib import Path
import subprocess
import sys
from math import prod,isqrt
from flint import fmpz

base=Path(__file__).resolve().parent

def factor_pairs(q,b,d):
    source=b*(b+d)-d
    factors=fmpz(source).factor()
    assert all(t.is_prime() and j>0 for t,j in factors)
    assert prod(int(t)**j for t,j in factors)==source
    divs=[1]
    for t,j in factors:
        divs=[y*int(t)**i for y in divs for i in range(j+1)]
    hits=[]
    for x in divs:
        if x*x>=source or (x+b)%d or (source//x+b)%d:continue
        r,s=(x+b)//d,(source//x+b)//d
        if q<r<s and r%2 and s%2:hits.append((r,s))
    return hits,len(divs)

def q_bounds(p):
    h=16588800*(p+1); c=16588957*p
    minimum=max(p,h//(c-h))+1
    lo,hi=1,minimum
    while h*(hi+1)**3>c*hi**3:hi*=2
    while lo<hi:
        mid=(lo+hi+1)//2
        if h*(mid+1)**3>c*mid**3:lo=mid
        else:hi=mid-1
    return minimum,lo

def sieve(n):
    flags=bytearray([1])*(n+1)
    flags[:2]=bytes(2)
    for t in range(2,isqrt(n)+1):
        if flags[t]:flags[t*t::t]=bytes((n-t*t)//t+1)
    return [t for t,flag in enumerate(flags) if flag]

def run(p,lo,hi):
    l,h=q_bounds(p)
    lo,hi=max(l,lo),min(h,hi)
    assert lo<=hi
    digest=hashlib.sha256()
    all_primes=eligible=0
    small=sieve(isqrt(hi))
    for i in range(lo,hi+1,1000000):
        last=min(hi,i+999999)
        flags=bytearray([1])*(last-i+1)
        for a in small:
            if a*a>last:break
            start=max(a*a,-(-i//a)*a)
            if start<=last:flags[start-i::a]=bytes((last-start)//a+1)
        n=sum(flags)
        for a in (7,11,17,19,23,29):
            j=(-1-i)%a
            if j<len(flags):flags[j::a]=bytes((len(flags)-j-1)//a+1)
        all_primes+=n;eligible+=sum(flags)
    ct=Counter();totals=[]
    proc=subprocess.Popen([str(base/'check_sums'),str(p),str(lo),str(hi)],stdout=subprocess.PIPE,text=True)
    try:
        for line in proc.stdout:
            item=line.split()
            if item[0]=='FACTOR':
                _,a,z=item;assert int(a)==p;q=int(z);assert lo<=q<=hi
                b=16588800*(p+1)*(q+1);d=16588957*p*q-b
                hits,n=factor_pairs(q,b,d)
                digest.update(line.encode());ct['factorizations']+=1;ct['divisors']+=n
                if hits:raise RuntimeError(('Ordered integer roots',p,q,hits))
            elif item[0]=='TOTAL':
                totals.append(list(map(int,item[1:])))
            else:
                raise RuntimeError('Inspect native candidate or error: '+line)
        assert proc.wait()==0 and len(totals)==1
    finally:
        if proc.poll() is None:proc.terminate();proc.wait()
    a,l,h,npr,index,hard,dr,sums,hits=totals[0]
    assert (a,l,h)==(p,lo,hi) and npr==all_primes and index==eligible
    assert hard==ct['factorizations'] and hits==0
    print('p',p,'q',lo,hi,'all primes',all_primes,'eligible pairs',index,'direct r',dr,
          'sum residues',sums,dict(ct),'factor queue SHA256',digest.hexdigest(),'odd completions',hits,flush=True)
    return {'all q primes':all_primes,'eligible pairs':index,'direct tests':dr,'sum residues':sums,
            'factorizations':ct['factorizations'],'divisors':ct['divisors'],'ordered odd completions':hits}

if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('p',type=int);ap.add_argument('lo',type=int);ap.add_argument('hi',type=int)
    a=ap.parse_args()
    if not __debug__:raise RuntimeError('Enable assertions')
    assert factor_pairs(3,62,23)[0]==[(5,7)] and (3001,9005999) in factor_pairs(3,3000,1)[0]
    run(a.p,a.lo,a.hi)
