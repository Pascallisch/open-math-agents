"""Recompute source witness coverage below a specified index cutoff, without cached maxima."""
import argparse, sys, json
from pathlib import Path
from fractions import Fraction as F
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-contributing-blocks'))
from orthants import Certificates, prime, mersenne, small, ratio, cap, primes

def main(src,previous):
    threshold=2-F(174243892451,10**24)
    singles=prod(ratio(p,1) for p in small(60))*F(2**60,2**60-2)
    all_m=prod(ratio(p,-1) for p in small(60))*F(2**60,2**60-2)
    assert all_m*F(13,12)<threshold
    one=Certificates()
    for p in (5,11):
        d=one.load(src/f'single-ordinary-{p}.json')
        assert one.envelope((p,),d['cutoff'],all_m=True)<threshold
    # The previous two-block theorem provides an index margin greater than 10^-7.
    # Removing all but one copy of a repeated Mersenne multiplies by at most 1/(1-1/p^2).
    assert (2-F(1,10**7))*F(8191**2,8191**2-1)<threshold
    assert singles*F(7**2,7**2-1)*F(11,10)*F(13,12)<threshold
    assert singles*F(3**2,3**2-1)*F(19,18)*F(23,22)<threshold
    largest=F(0)
    edges=F(0)
    def nextprime(start):
        x=start+1
        while not prime(x) or mersenne(x):x+=1
        return x
    for path in sorted(src.glob('two-ordinary-m*-p*.json')):
        db=Certificates();d=db.load(path);m,p=d['m'],d['p']
        bound=one.envelope((m,p),60)
        edges=max(edges,bound*ratio(nextprime(d['q_cap']),-1))
        assert [r[0] for r in d['roots']]==primes(p,d['q_cap'])
        for q,J,*_ in d['roots']:largest=max(largest, db.envelope((m,p,q),J))
    print('mixed gap',2-largest,flush=True)
    assert largest<threshold and edges<threshold
    fifty=Certificates();fifty.load(previous)
    assert singles*F(13,12)*F(17,16)*F(19,18)<threshold
    caps={(a['p'],a['q']):a['r_cap'] for a in json.loads((src/'three-ordinary-caps.json').read_text())}
    for p,q0 in ((5,235),(11,16)):
        assert singles*ratio(p,-1)*ratio(q0,-1)**2<threshold
        for q in primes(p,q0-1):
            bound=fifty.envelope((p,q),60)
            first=nextprime(max(q,caps.get((p,q),q)))
            edges=max(edges,bound*ratio(first,-1))
    print('edge gap',2-edges,flush=True);assert edges<threshold
    total=0;largest=F(0)
    for lo,hi,file in ((0,10000,'three-ordinary-through-10000.json'),(10000,216747,'three-ordinary-through-216747-pair-107.json')):
        db=Certificates();d=db.load(src/file)
        for p,q,top,rows in d['roots']:
            assert top==caps[p,q]
            assert [r[0] for r in rows]==primes(max(q,lo),min(hi,top))
            for r,J,*_ in rows:
                largest=max(largest,db.envelope((p,q,r),J));total+=1
        print('roots',total,'cumulative minimum gap',2-largest,flush=True)
    assert total==25644 and largest<threshold

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
