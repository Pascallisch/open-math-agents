"""Exact-rational coverage and a fresh direct character replay at representative primes."""
import argparse
from bisect import bisect_left,bisect_right
import gzip
import json
from pathlib import Path
from sympy import isprime
from cofactor_pair_window import primes


V=3003**2
X=22022
K=X-1


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('bounds')
    file=parser.parse_args().bounds
    with gzip.open(Path(__file__).with_name('cofactor-stationary-inputs-10m.jsonl.gz'),'rt') as f:
        data=[json.loads(line) for line in f]
    pool=[t for t,card in data if isinstance(card,list)]
    all_primes=primes(V+1,2*V)
    positions={p:i for i,p in enumerate(pool)}
    with open(file) as source:
        total,windows,scale,cap=map(int,next(source).split())
        assert list(map(int,next(source).split()))==pool
        table={}
        for _ in range(windows):
            first,stop,lo,hi,nrows=map(int,next(source).split())
            values=list(map(int,next(source).split()))
            assert len(values)==2*nrows
            table[(first,stop)]=(lo,hi,values[::2])
    start=end=0
    prod_start=den_start=prod_end=den_end=old_c=old_s=1
    matched=samples=prime_samples=small=0
    for first in range(total):
        while start<total and (V+1)*(X*den_start-K*prod_start)>2*X*den_start:
            t=pool[start]
            prod_start*=t
            den_start*=t-1
            old_c*=t*t
            old_s*=t*t+t+1
            start+=1
        while end<total and 20*X*den_end<=cap*V*(X*den_end-K*prod_end):
            t=pool[end]
            prod_end*=t
            den_end*=t-1
            end+=1
        before=start+((V+1)*(X*den_start-K*prod_start)>2*X*den_start)
        after=end+(20*X*den_end<=cap*V*(X*den_end-K*prod_end))
        small+=before-first-1
        p0,d0,c,s=prod_start,den_start,old_c,old_s
        for stop in range(before,after):
            if stop>before:
                t=pool[stop-1]
                p0*=t
                d0*=t-1
                c*=t*t
                s*=t*t+t+1
            flo,fhi,out=table[first,stop]
            matched+=1
            exact_lo=scale*X*c//(X*c-K*s)
            exact_hi=-(-scale*X*d0//(X*d0-K*p0))
            assert exact_lo-1<=flo<=exact_lo and exact_hi<=fhi<=exact_hi+1
            rmax=2*X*d0//(X*d0-K*p0)-1
            last=bisect_right(all_primes,rmax)-1
            if last<0:
                continue
            for idx in sorted({0,last//2,last}):
                r=all_primes[idx]
                if first<=positions.get(r,-1)<stop:
                    continue
                low=X*c*r*r//(X*c*r*r-K*s*(r*r+r+1))
                high=X*d0*(r-1)//(X*d0*(r-1)-K*p0*r)
                softlo=flo*r*r//(scale*r*r-(flo-scale)*(r+1))
                softhi=fhi*(r-1)//(scale*r-fhi)
                assert softlo<=low<=high<=softhi
                samples+=1
                for q in {max(r+1,low),high}:
                    if q<=r or q<low or q>high or first<=positions.get(q,-1)<stop or not isprime(q):
                        continue
                    prime_samples+=1
                    good={(a,b) for a in range(3) for b in range(3)}
                    for l in out:
                        if not r%l or not q%l:
                            good=set()
                            break
                        good={(a,b) for a,b in good if
                              pow((X*c*pow(r,a,l)*pow(q,b,l))%l,(l-1)//3,l)==1}
                        if not good:
                            break
                    assert not good
        t=pool[first]
        prod_start//=t
        den_start//=t-1
        prod_end//=t
        den_end//=t-1
        old_c//=t*t
        old_s//=t*t+t+1
    assert matched==windows
    ceiling_y=2*(V-832)
    finite_gap=V*(2*ceiling_y+1)-(ceiling_y+1)**2
    assert finite_gap==1662*ceiling_y+V-1>0
    print(json.dumps(dict(windows_exactly_rebuilt=matched,impossible_small=small,
                          all_old_windows=total*(total+1)//2,two_prime_ceiling=ceiling_y,
                          finite_gap_numerator=finite_gap,
                          exact_unrestricted_first_samples=samples,
                          independent_prime_pair_samples=prime_samples),separators=(',',':')))


if __name__=='__main__':
    main()
