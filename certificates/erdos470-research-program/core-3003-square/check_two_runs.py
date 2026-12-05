"""Count all placements by separator positions and test the 30 residual two-run supports."""
from bisect import bisect_left
from itertools import accumulate
from math import comb, prod
from pathlib import Path
import json
from close_pair import V,Y,K,X,sieve
from squared_filter import UNIT,ceildiv,eligible

def count_windows(block):
    # Lists indexed by the exact number of squared primes selected in this block.
    terms=sorted((UNIT//p**3 for p in block if eligible(p)),reverse=True)
    small=[0]+list(accumulate(reversed(terms)))
    large=[0]+list(accumulate(t+1 for t in terms))
    return small,large

def audit(rows, palette):
    failed=0
    for i,j,r,s,_,_,first,end1,start2,last in rows:
        old=palette[i:i+j]
        new=palette[r:r+s]
        assert (old[0],old[-1],new[0],new[-1])==(first,end1,start2,last)
        assert j>=3 and s>=3 and r-(i+j)>=2
        ps=old+new
        k=len(ps)
        denom=K*prod(ps)
        numerator=denom-X*prod(p-1 for p in ps)
        if numerator<=0:
            failed+=1
            continue
        low=(UNIT*numerator)//denom-ceildiv(UNIT*k,V**5)
        high=ceildiv(UNIT*numerator,denom)+ceildiv(UNIT*k*(k-1),2*V**6)+ceildiv(UNIT,K*V**6)
        s1,b1=count_windows(old)
        s2,b2=count_windows(new)
        for lo,hi in zip(s1,b1):
            idx=bisect_left(b2,low-hi)
            if idx<len(b2):
                assert lo+s2[idx]>high,(i,j,r,s,idx)
        failed+=1
    return failed

def main():
    flags=sieve(Y)
    primes=[p for p in range(V+1,Y+1) if flags[p]]
    n=len(primes)
    gap=max(q-p for p,q in zip(primes,primes[1:]))
    assert gap==180
    print('Maximum adjacent prime gap:',gap)
    # Number at each rank k and r runs: split k selected and n-k unselected
    # among positive internal parts, with two possibly empty boundary parts.
    one=sum(n-k+1 for k in range(410,819))
    two=sum((k-1)*comb(n-k+1,2) for k in range(410,819))
    long2=sum((k-5)*comb(n-k,2) for k in range(410,819))
    assert long2==37562976078620260
    print('One run:',one,'exactly two runs:',two,'sum:',one+two)
    print('Two runs each length >=3 with >=2 skipped in between:',long2)
    local=Path(__file__).with_name('cofactor-stationary-two-runs.json')
    receipt=local if local.is_file() else Path(__file__).resolve().parent.parent/'existence'/local.name
    test=json.loads(receipt.read_text())
    assert test['support_count']==long2 and test['cubic_near']==30
    print('Residual rows excluded by direct defect and two independent squared-count ranges:',audit(test['hits'],primes))

if __name__=='__main__': main()
