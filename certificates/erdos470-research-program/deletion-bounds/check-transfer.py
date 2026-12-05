"""Construct divisor certificates and compare symbolic columns with direct addition."""
import argparse
import json
from itertools import combinations
from math import gcd,isqrt
from pathlib import Path
from terminal_columns import lattice,val

def divisors(n):
    small=[k for k in range(1,isqrt(n)+1) if n%k==0]
    return sorted(set(small + [n//k for k in small]))

def subset(coins,target):
    covered=1
    history=[]
    for coin in coins:
        history.append(covered)
        covered |= covered<<coin
    if not (covered>>target)&1:
        return None
    answer=[]
    for coin,prior in reversed(list(zip(coins,history))):
        if not (prior>>target)&1:
            answer.append(coin)
            target-=coin
    assert target==0
    return sorted(answer)

def bit_coverage(coins):
    bits=1
    for x in coins:
        bits |= bits<<x
    return bits

def exact_even():
    b=17272
    divs=divisors(b)
    S=sum(divs)
    bits=bit_coverage(divs)
    assert subset(divs[:-1],b) is None and S>2*b
    near=subset(divs[:-1],b-1)
    assert near is not None
    primes=[r for r in range(S//2+1,S+1) if gcd(r,b)==1 and len(divisors(r))==2 and not (bits>>r)&1]
    assert primes==[23833,28151,30259,30293,32503]
    h=S+1-bits.bit_count()
    assert h==194
    result=[]
    for r,q in combinations(primes,2):
        assert 3*h+1<r<q<=S and (3*h+1)*q<=r*S
        for k in range(1,3*h+2):
            y,x=divmod(k*q,r)
            digits=[x,y,r-k]
            if all((bits>>v)&1 for v in digits):
                rows=[subset(divs,v) for v in digits]+[near]
                coins=sorted(v*a for row,a in zip(rows,[1,r,q,r*q]) for v in row)
                assert len(set(coins))==len(coins)
                n=b*r*q
                assert sum(coins)==n and all(0<z<n and n%z==0 for z in coins)
                result.append(dict(r=r,q=q,N=n,k=k,proper_divisors=coins))
                break
        else:
            raise AssertionError((r,q))
    return result

def test_columns(W,d):
    p=W+2 if d==1 else W-2
    s=W-d
    S=W+s
    P=set(range(s+1))-{2,7,11,22,s-2,s-7,s-11,s-22}
    D=P|{W+z for z in P}
    single=sum(1<<z for z in D)
    bits=0
    for z in D:
        bits |= single<<(p*z)
    T=S*(p+1)
    holes_mask=((1<<(T+1))-1)^bits
    predicted=lattice(d)[4]
    assert holes_mask.bit_count()==len(predicted)
    assert all((holes_mask>>val(f,p))&1 for f in predicted)
    return (W,d,p,len(predicted))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',type=Path)
    args=parser.parse_args()
    rows=exact_even()
    print('All ten pairs of separately weird extensions admit checked divisor representations.')
    print('Control N and certificate lengths:',[(r['N'],len(r['proper_divisors'])) for r in rows])
    if args.save:
        args.save.write_text(json.dumps(rows,indent=2)+'\n')
    for W,d in [(675,1),(675,2),(2025,1),(2025,2)]:
        print('Direct row-union model:',test_columns(W,d))
