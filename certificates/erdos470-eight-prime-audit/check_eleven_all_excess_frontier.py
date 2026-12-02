"""Exclude whole prime-prefix subtrees in the squarefree eleven-factor 1155 case."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys

library = Path(__file__).resolve().parent
sys.path.insert(0,str(library))
import check_ten_repeated as repeated
import check_ten_squarefree_prefix as engine

PAIR_VALUE = 73917725456762881
FACTORS = (283,52807,4946188501)
ordinary_pairs = repeated.integer_pairs

def near_547_pairs(S,D,low,high,excess):
    """A supplied exact factorization avoids scanning 270 million integers for one prefix."""
    common = gcd(S,D)
    assert excess % common == 0
    s,d,e = S//common,D//common,excess//common
    determinant = s*(s+d)-d*e
    if determinant != PAIR_VALUE:
        yield from ordinary_pairs(S,D,low,high,excess)
        return
    assert prod(FACTORS)==PAIR_VALUE
    assert len(set(FACTORS))==len(FACTORS)
    assert all(all(p%i for i in range(2,isqrt(p)+1)) for p in FACTORS)
    for powers in product((0,1),repeat=len(FACTORS)):
        h=prod(p**i for p,i in zip(FACTORS,powers))
        x,r=divmod(h+s,d)
        y,t=divmod(determinant//h+s,d)
        if not r and not t and low<=x<=high and x<y:
            yield x,y

def next_window(primes, cap_floor, stats):
    """Possible next primes are the explicit exceptions plus a prime in the inclusive interval."""
    m=1155*prod(primes)
    sigma=2304*prod(p+1 for p in primes)
    deficit=2*m-sigma
    assert deficit>0
    remaining=7-len(primes)
    last=primes[-1]
    common=gcd(2*m,sigma)
    blocks=engine.CORE+tuple((p,1) for p in primes)
    def eligible(e):
        return e>=cap_floor and e%36 in (6,30)
    def feasible(p):
        return sigma*(p+1)**remaining>2*m*p**remaining
    low=max(last,sigma//deficit)
    if not feasible(low+1):return [],None
    cap=0
    result=engine.limits(blocks,m,sigma,remaining,stats,eligible)
    if result is not None:
        margin,gap,width,cap=result
        if (2*remaining*m*gap <= common*width
                and (sigma-m-margin)*(last+1) >= sigma):
            stats['packed']+=1
            return [],None
        if cap*common>=2*(remaining-1)*m:
            low=max(low,cap)
    if not feasible(low+1):return [],None
    left,right=low+1,(2*remaining*m-1)//deficit
    while left<=right:
        mid=(left+right)//2
        if feasible(mid):
            left=mid+1
        else:
            right=mid-1
    high=right
    if high<=low:return [],None
    exceptional=[]
    if cap>low and cap*common>=2*(remaining-3)*m:
        exceptional=sorted(repeated.exceptions(m,sigma,cap,remaining,low,min(high,cap),stats))
        low=max(low,cap)
    if low>=high or (high-low<=100 and repeated.nextprime(low)>high):
        return exceptional,None
    return exceptional,[low+1,high]

def verify(floor, output):
    repeated.integer_pairs=near_547_pairs
    roots=0; second=0; pairs_left=0; closed={}
    rows=[]; total=Counter()
    for p in repeated.primes_between(388,2297):
        roots+=1
        exact,interval=next_window((p,),floor,total)
        qvals=list(exact)
        if interval:qvals.extend(repeated.primes_between(interval[0]-1,interval[1]))
        second+=len(qvals)
        windows=[]
        for q in sorted(set(qvals)):
            extra,span=next_window((p,q),floor,total)
            if extra or span:
                windows.append([q,extra,span])
        rows.append({'p':p,'q_windows':windows})
        pairs_left+=len(windows)
        if not windows:
            closed[p]=True
    if output:output.write_text('\n'.join(json.dumps(row,separators=(',',':')) for row in rows)+'\n')
    print('roots',roots,'first-stage pairs',second,'surviving pairs',pairs_left,
          'closed roots',len(closed),'counts',dict(total),flush=True)
    print('surviving roots through 1151',[(r['p'],r['q_windows']) for r in rows
                                           if r['p']<=1151 and r['q_windows']],flush=True)
    if floor==10002:
        assert (roots,second,pairs_left,len(closed))==(266,73528,9240,158)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--floor',type=int,choices=(6,2370,10002),default=10002)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    verify(args.floor,args.output)
