"""Recheck relaxed index inequalities before applying the margin to a fourth block."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path
import json
from verify_three_ordinary import static_bound,prime
from verify_single_ordinary import prime as prime_direct

home=Path(__file__).parent
delta=F(1,10**13)
target=2-delta
mu=F(67108864,42303065)

def next_ordinary(x):
    q=x+1
    while not prime(q) or q&(q+1)==0:q+=1
    return q

def small_two(m,p):
    if p>=13:return mu*F(m*m,m*m-1)*F(p,p-1)
    D=json.loads((home/('single-ordinary-'+str(p)+'.json')).read_text())
    ps=D['primes'];ws=[w['exponents'] for w in D['certificates']]
    opts=[]
    for i,v in enumerate(ps):
        C={es[i]-1 for es in ws if es[i]}
        if v in (m,p):opts.append(sorted(C)+[None])
        else:opts.append(sorted({e for e in C if e<=1}|{1}))
    high=F(0)
    for vec in product(*opts):
        if any(all(a is None or a>=b for a,b in zip(vec,w)) for w in ws):continue
        cap=prod(F(q,q-1) if e is None else F(q**(e+1)-1,(q-1)*q**e) for q,e in zip(ps,vec))
        high=max(high,cap)
    return high*F(D['tail_upper'])

def main():
    old=json.loads((home.parents[1]/'fifty-divisors'/'mersenne-all-excess.json').read_text())['certificates']
    assert F(4657471,2357568)<target
    for p in (5,11):
        d=json.loads((home/('single-ordinary-'+str(p)+'.json')).read_text())
        assert F(d['minimum_gap'])>delta
    assert (2-F(1,10**7))*F(8191**2,8191**2-1)<target
    assert mu*F(3**2,3**2-1)*F(101,100)**2<target
    expected={(3,5):808,(3,11):52,(3,13):30,(3,17):19,(7,5):2199,(31,5):130,(127,5):116}
    for m in (3,7,31,127):
        for p in range(5,101):
            if not prime(p) or p&(p+1)==0:continue
            u=next_ordinary(p)
            crude=mu*F(m*m,m*m-1)*F(p,p-1)*F(u,u-1)
            if (m,p) not in expected:assert crude<target
            else:
                q=next_ordinary(expected[m,p])
                assert small_two(m,p)*F(q,q-1)<target
    minmixed=F(1)
    for path in home.glob('two-ordinary-m*-p*.json'):
        d=json.loads(path.read_text())
        for r,j,_,s in d['roots']:minmixed=min(minmixed,2-F(s)*F(2**j,2**j-2))
    assert minmixed>delta
    assert mu*F(13,12)*F(17,16)*F(19,18)<target
    groups=defaultdict(list)
    for c in old:
        f=dict(c['factors'])
        if all(r&(r+1) or e<=1 for r,e in f.items()):groups[tuple(sorted(r for r in f if r&(r+1)))].append(f)
    edges=[];retained=0
    for p,stop in ((5,235),(11,16)):
        assert mu*F(p,p-1)*F(stop,stop-1)**2<target
        for q in range(p+2,stop,2):
            if not prime(q) or q&(q+1)==0:continue
            cap,_=static_bound((p,q),60,groups);cap*=F(2**60,2**60-2)
            x=2/(2-cap);last=(x.numerator-1)//x.denominator
            n=next_ordinary(max(q,last))
            edges.append((2-cap*F(n,n-1),p,q,n))
            retained+=last>q
    assert retained==42 and min(edges)[0]>delta
    smallbody=F(1)
    for path in home.glob('three-ordinary-through-*.json'):
        D=json.loads(path.read_text())
        for p,q,cap,rs in D['roots']:
            for r,j,_,s in rs:smallbody=min(smallbody,2-F(s)*F(2**j,2**j-2))
    assert smallbody>delta
    ms=(3,7,31,127,8191,131071,524287,2147483647)
    for q in (59,109):
        count=0
        for u,v in product((1,2,3,4,5,6,None),(1,2,None)):
            for bits in product((0,1),repeat=len(ms)):
                f={5:u,q:v,**dict(zip(ms,bits))}
                if any(all(p in f and (f[p] is None or f[p]>=e) for p,e in c['factors']) for c in old):continue
                cap=prod(F(p,p-1) if e is None else F(p**(e+1)-1,(p-1)*p**e) for p,e in f.items())*F(2**60,2**60-2)*F(10001,10000)
                if cap<target:continue
                count+=1
                assert bits[0]==bits[1]==bits[2]==1
                assert u in (2,5) if q==59 else u==5 or (u in (6,None) and v==1)
        assert count==(32 if q==59 else 38)
    print('uniform margin',delta,'initial two-block margin used',F(1,10**7),'mixed finite minimum',minmixed,
          'three-ordinary body minimum',smallbody,'first omitted ordinary edge min',min(edges),flush=True)
if __name__=='__main__':main()
