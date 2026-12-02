"""Close the upper fifth-prime branch using the inventories of deficit-six prefixes."""
from argparse import ArgumentParser
from bisect import bisect_left,bisect_right
from collections import Counter
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

directory=Path(__file__).resolve().parent
sys.path.insert(0,str(directory))
from check_eleven_all_excess_frontier import engine, library, verify
sys.path.insert(0,str(library))
from check_eleven_2310_high_primes import prime_list

DIGEST='067ddcc259d79a72580de9d9c20667a852de9b724918e926746c4595508450a5'
FLOOR=100002

def covers(primes):
    r=7-len(primes)
    m=1155*prod(primes)
    sigma=2304*prod(p+1 for p in primes)
    D=2*m-sigma
    if D<=0:
        return True
    info=engine.profile(engine.CORE+tuple((p,1) for p in primes))
    if info is None:
        return False
    margin,gap,_=info
    delta=2*margin-1
    width=sigma-m-delta
    G=gcd(2*m,sigma)
    if delta>FLOOR or gap>G or (G-1)*width<m:
        return False
    if (gap+1)*width<gap*m:
        return False
    cap=min(width,(m+width)//gap)
    # At each intermediate prefix with at least two further primes still to
    # choose, D>=30 follows from the upper-prefix exclusion of D=6.
    if r>=3 and cap*max(30,G)<2*(r-1)*m:
        return False
    # Use the exact current D before invoking the generic later-stage bound.
    return cap*D>=2*r*m or sigma*(cap+2)**r<=2*m*(cap+1)**r

def confirm(frontier_path):
    assert sha256(frontier_path.read_bytes()).hexdigest()==DIGEST
    rows=[json.loads(line) for line in frontier_path.read_text().splitlines()]
    upper=[row for row in rows if row['p']>=1153]
    largest=max(s[1] for row in upper for _,_,s in row['q_windows'] if s)
    prime_table=prime_list(largest+32)
    count=Counter()
    for row in upper:
        p=row['p']
        if covers((p,)):
            count[1]+=1
            continue
        for q,exceptions,span in row['q_windows']:
            if covers((p,q)):
                count[2]+=1
                continue
            candidates=list(exceptions)
            if span:
                candidates.extend(prime_table[bisect_left(prime_table,span[0]):
                                               bisect_right(prime_table,span[1])])
            for t in candidates:
                assert covers((p,q,t)), (p,q,t)
                count[3]+=1
    print('Upper fifth primes',len(upper),'covered seed profiles by number of high primes',
          dict(sorted(count.items())),flush=True)
    assert len(upper)==152 and sum(count.values())==54975
    # At the exceptional lower seed, D=6. Every next factor up to the
    # interleaving cap is nevertheless covered by its initial profile.
    m=1155*547*1291
    sigma=2304*548*1292
    margin,gap,_=engine.profile(engine.CORE+((547,1),(1291,1)))
    W=sigma-m-2*margin+1
    B=min(W,(m+W)//gap)
    assert (m,sigma,margin,gap,B)==(815634435,1631268864,3,2,815634424)
    assert (gap+1)*W>=gap*m and B*30>=8*m and B*6>=4*m
    assert 271930951<=B
    print('At the remaining seed the next prime exceeds',B)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('--frontier',type=Path,help='reuse the exact hash-checked prime window file')
    args=ap.parse_args()
    if args.frontier:
        confirm(args.frontier)
    else:
        with TemporaryDirectory() as dest:
            frontier=Path(dest)/'frontier.jsonl'
            verify(10002,frontier)
            confirm(frontier)
