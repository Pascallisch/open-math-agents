"""Certify an odd abundant divisor cover using unions of maximal exponent boxes."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

@lru_cache(None)
def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))

def mersenne(n):
    return n > 1 and (n & (n + 1)) == 0

@lru_cache(None)
def small(j):
    # Lucas-Lehmer at prime lengths includes every Mersenne prime through j.
    ans = [3]
    for k in range(3, j + 1, 2):
        if not prime(k):
            continue
        v, s = 2**k - 1, 4
        for _ in range(k - 2):
            s = (s*s - 2) % v
        if s == 0:
            ans.append(v)
    return tuple(ans)

@lru_cache(None)
def ratio(p, e):
    if e < 0:
        return F(p, p-1)
    return F(p**(e+1)-1, (p-1)*p**e)

def subset(a, b):
    return all(t < 0 or 0 <= s <= t for s,t in zip(a,b))

class Certificates:
    def __init__(self):
        self.records = {}
        self.ordinary = {}
    def add(self, factors, total, excess, summands):
        fs=tuple(sorted(factors))
        if len(dict(fs))!=len(fs) or any(e<1 or not prime(p) for p,e in fs):
            raise ValueError(('factorization',total))
        n=prod(p**e for p,e in fs)
        s=prod((p**(e+1)-1)//(p-1) for p,e in fs)
        ds=tuple(map(int,summands))
        assert n==int(total) and s-2*n==int(excess)>0
        assert sum(ds) in (n,s-2*n) and len(ds)==len(set(ds)) and all(0<d<n and n%d==0 for d in ds)
        if fs not in self.records:
            self.records[fs]=n
            ordinary=tuple(p for p,e in fs if not mersenne(p))
            self.ordinary.setdefault(ordinary,[]).append(fs)
    def load(self, file):
        obj=json.loads(file.read_text())
        for c in obj['certificates']:
            if 'exponents' in c:
                f=[(p,e) for p,e in zip(obj['primes'],c['exponents']) if e]
            else:
                f=[tuple(row) for row in c['factors']]
            ds=c.get('summands',c.get('witness',c.get('omitted')))
            self.add(f,c["n"],c["excess"] if "excess" in c else int(c["sigma"])-2*int(c["n"]),ds)
        return obj

    def envelope(self, free, j, all_m=False):
        bases=tuple(sorted(set(free)|set(small(j))))
        ordinary=sorted(p for p in free if not mersenne(p))
        high=tuple(-1 if (p in free or all_m) else 1 for p in bases)
        # Each cap vector describes every exponent from zero through that cap.
        boxes=[high]
        patterns=[]
        for i in range(len(ordinary)+1):
            for key in combinations(ordinary,i):
                for f in self.ordinary.get(key,[]):
                    if all(p in bases and (e<=1 or p in free or all_m) for p,e in f):
                        patterns.append(tuple((bases.index(p),e) for p,e in f))
        for pattern in sorted(patterns,key=lambda row:(len(row),sum(e for _,e in row))):
            residual=set()
            for u in boxes:
                if any(0<=u[i]<e for i,e in pattern):
                    residual.add(u)
                else:
                    # Fail divisibility by at least one prime of this certificate.
                    for i,e in pattern:
                        residual.add(u[:i]+(e-1,)+u[i+1:])
            if len(residual)==len(boxes) and all(b in residual for b in boxes):
                continue
            boxes=[]
            # A larger box supersedes every subbox it contains.
            for u in sorted(residual,key=lambda x:sum(v if v>=0 else 10**6 for v in x),reverse=True):
                if not any(subset(u,b) for b in boxes):
                    boxes.append(u)
        tail=F(2**j,2**j-2)
        return max(prod(ratio(p,e) for p,e in zip(bases,u)) for u in boxes)*tail

def primes(lo,hi):
    return [q for q in range(lo+1,hi+1) if prime(q) and not mersenne(q)]

def cap(index):
    assert index<2
    upper=2/(2-index)
    return (upper.numerator-1)//upper.denominator

def main(src, previous, series):
    m=Certificates()
    ones={p:m.load(src/f'single-ordinary-{p}.json') for p in (5,11)}
    bound=lambda flex:m.envelope(flex,60)
    singles=prod(ratio(v,1) for v in small(60))*F(2**60,2**60-2)
    assert prod(ratio(v,-1) for v in small(60))*F(2**60,2**60-2)*F(13,12)<2
    if series=='first':
        for p,d in ones.items():
            top=m.envelope((p,),d['cutoff'],True)
            assert top<2
            print('one ordinary base',p,'gap',2-top)
        assert singles*F(7**2,7**2-1)*F(11,10)*F(13,12)<2
        assert singles*F(3**2,3**2-1)*F(19,18)*F(23,22)<2
        for path in sorted(src.glob('two-ordinary-m*-p*.json')):
            d=json.loads(path.read_text())
            a,b=d['m'],d['p']
            upper=cap(bound((a,b)))
            assert upper<=d['q_cap']
            x=Certificates();x.load(path)
            roots={line[0]:line[1] for line in d['roots']}
            assert set(primes(b,d['q_cap']))==set(roots)
            for q,j in roots.items():
                assert x.envelope((a,b,q),j)<2,(a,b,q)
            print('mixed',a,b,'proved upper cap',upper,'checked',len(roots),flush=True)
        return
    m=Certificates();m.load(previous)
    assert singles*F(13,12)*F(17,16)*F(19,18)<2
    files=[src/'three-ordinary-through-10000.json',src/'three-ordinary-through-216747-pair-107.json']
    covered={}
    for p,q0 in ((5,235),(11,16)):
        assert singles*ratio(p,-1)*ratio(q0,-1)**2<2
        for q in primes(p,q0-1):
            top=cap(bound((p,q)))
            if top>q:
                covered[p,q]=top
    expected={(r['p'],r['q']):r['r_cap'] for r in json.loads((src/'three-ordinary-caps.json').read_text())}
    assert all(k in expected and top<=expected[k] for k,top in covered.items())
    assert all(top<=10000 or key in [(5,59),(5,107),(5,109)] for key,top in covered.items())
    count=0
    for i,path in enumerate(files):
        database=Certificates();d=database.load(path)
        assert not d['missing']
        for p,q,advertised,rows in d['roots']:
            top=expected[p,q]
            assert advertised==top
            assert [v[0] for v in rows]==primes(max(q,10000 if i else q),min(top,216747 if i else 10000))
            for r,j,*_ in rows:
                assert database.envelope((p,q,r),j)<2,(p,q,r)
                count+=1
        print('checked distinct factorizations',len(database.records),'cumulative roots',count,flush=True)
    print('caps',sorted(covered.items(),key=lambda kv:-kv[1])[:3])
    assert count==25644 and len(covered)==42

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('src',type=Path)
    cli.add_argument('fifty',type=Path)
    cli.add_argument('series',choices=['first','three'])
    args=cli.parse_args()
    main(args.src,args.fifty,args.series)
