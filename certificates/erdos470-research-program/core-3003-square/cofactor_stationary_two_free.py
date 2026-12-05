"""Prepare rigorous bounds for adding two arbitrary prime powers to a stationary core."""
import argparse
import json
from cofactor_stationary_inverse import (V, X, SCALE, active_rows, build_bounds, ceiling,
                                        character_tables, first_true, pool)


PRECISION=1<<32


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output')
    parser.add_argument('--tenths',type=int,default=11,
                        help='use numerator in the relative ceiling f<=numerator*V/20')
    args=parser.parse_args()
    ceiling_numerator=args.tenths
    assert 10<ceiling_numerator<=20
    total_primes,rows=pool()
    old_bounds=build_bounds(rows)
    tables=character_tables(rows)
    records=[]
    too_low=transitions=0
    n=len(rows)
    for first in range(n):
        def possible(stop):
            low,_=old_bounds(first,stop)
            return (V+1)*low<=2*X*SCALE
        def past_limit(stop):
            low,_=old_bounds(first,stop)
            return ceiling_numerator*V*low<20*X*SCALE
        before=first_true(first+1,n+1,possible)
        after=first_true(before,n+1,past_limit)
        too_low+=before-first-1
        if after<=n:
            _,hi=old_bounds(first,after)
            transitions+=ceiling_numerator*V*hi>=20*X*SCALE
        for stop in range(before,after):
            low,high=old_bounds(first,stop)
            assert high>=low>0
            flo=PRECISION*X*SCALE//high
            fhi=ceiling(PRECISION*X*SCALE,low)
            local=active_rows(tables,first,stop)
            records.append((first,stop,flo,fhi,local))
    with open(args.output,'w') as out:
        print(n,len(records),PRECISION,ceiling_numerator,file=out)
        print(*(t for t,_ in rows),file=out)
        for first,stop,flo,fhi,local in records:
            print(first,stop,flo,fhi,len(local),file=out)
            print(*(y for pair in local for y in pair),file=out)
    assert transitions==0
    print(json.dumps(dict(complete_prime_range=total_primes,eligible=n,possible=len(records),
               impossible_small=too_low,ambiguous_cutoff=transitions,
               min_rank=min(row[1]-row[0] for row in records),
               max_rank=max(row[1]-row[0] for row in records),
               ceiling_numerator=ceiling_numerator,ceiling_denominator=20),separators=(',',':')))


if __name__=='__main__':
    main()
