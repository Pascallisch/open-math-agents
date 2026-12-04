"""Independent interval coverage, exact prime counts and modular proof for Posca c=6,k=6."""

import argparse
import ctypes
import ctypes.util
import hashlib
import json
import re
from array import array
from ast import literal_eval
from bisect import bisect_left,bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

from sympy import nextprime
from audit_posca_22 import jobs,limits

CAP=10_000_000
K,L=276717814,301970625


def standard_primes(top):
    flags=bytearray(b"\x01")*(top+1)
    flags[:2]=b"\x00\x00"
    for p in range(2,isqrt(top)+1):
        if flags[p]:
            flags[p*p::p]=bytes((top-p*p)//p+1)
    return array("I",(i for i in range(top+1) if flags[i]))


def get_primecount(libdir):
    if libdir:
        known=Path(libdir)
        ctypes.CDLL(str(next(known.glob("libprimesieve.so.*.*"))),mode=ctypes.RTLD_GLOBAL)
        loaded=ctypes.CDLL(str(next(known.glob("libprimecount.so.*.*"))))
    else:
        loaded=ctypes.CDLL(ctypes.util.find_library("primecount"))
    count=loaded.primecount_pi
    count.argtypes=[ctypes.c_int64]
    count.restype=ctypes.c_int64
    return count


def odd_obstructions(primes,L):
    return [p for p in primes if 2<p<=10000 and pow(-L,(p-1)//2,p)!=1]


def final(a,b,p):
    A,B=a*(p*p+p+1),b*p*p
    d=B-A
    if d<=0:
        return None
    q=A//d+1
    if q>p and q*(d*q-A)==A-1:
        return q
    return None


def build_case():
    assert K == 142*sum(11**j for j in range(7)) and L == 1875*11**5
    return jobs(6,6)


def check_small_ranks():
    ratios=[]
    for c in (2,6):
        a=142*sum(11**j for j in range(c+1))
        b=1875*11**(c-1)
        left=a*(23**2+23+1)*(29**2+29+1)
        right=b*(23*29)**2
        assert left<right
        ratios.append([c,left,right])
    return ratios


def control(primes):
    qs=(23,29,31,37,41,43)
    X=prod(p*p+p+1 for p in qs)
    Y=prod(p*p for p in qs)
    assert gcd(X,Y)==1
    k=pow(X,-1,Y)
    l=(k*X-1)//Y
    a=k*prod(p*p+p+1 for p in qs[:-2])
    b=l*prod(p*p for p in qs[:-2])
    lo,hi=limits(a,b,qs[-3],2)
    assert lo<=qs[-2]<=hi and all(a%r for r in odd_obstructions(primes,l))
    assert final(a,b,qs[-2])==qs[-1]
    return [list(qs),lo,hi,k,l]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("main_log")
    parser.add_argument("interval_log")
    parser.add_argument("shard_log")
    parser.add_argument("--libdir")
    args=parser.parse_args()
    raw=[Path(name).read_bytes() for name in (args.main_log,args.interval_log,args.shard_log)]
    # Pin Posca's exact Git blobs, independently of any local copy or remote checkout.
    fingerprints=[hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() for data in raw]
    assert fingerprints==["187adbdc8fb1e3f3f2a49526397c6c87ad84283f",
                          "141002b1bef9b0b413ee1f96ba1f39ca61f4ac60",
                          "ee730f4d6001260138951dc4f51aaeb7f460ec5b"]
    ma,intervals,shards=[data.decode().splitlines() for data in raw]
    assert ma[1:51]==intervals[1:51]
    pattern=r"UNTESTED prefix=(\(.*\)) penultimate_prime_in=\[(\d+),(\d+)\]"
    reported={}
    for line in intervals[1:]:
        prefix,lo,hi=re.fullmatch(pattern,line).groups()
        key=literal_eval(prefix)
        assert key not in reported
        reported[key]=(int(lo),int(hi))
    primes=standard_primes(CAP)
    large_pi=get_primecount(args.libdir)
    @lru_cache(maxsize=None)
    def pi(n):
        return bisect_right(primes,n) if n<=CAP else large_pi(n)
    rows=build_case()
    main_count=0
    rebuilt={}
    bad=odd_obstructions(primes,L)
    prefix_rejections=Counter()
    surviving=[]
    exact_count=0
    for a,b,lo,hi,prefix in rows:
        if lo<=CAP:
            main_count+=pi(min(hi,CAP))-pi(lo-1)
        if hi>CAP:
            published_lo=max(CAP+1,int(nextprime(lo-1)))
            rebuilt[tuple(prefix)]=(published_lo,hi)
            assert any(p%3==1 for p in prefix)
        obstruction=next((r for r in bad if a%r==0),None)
        if obstruction is not None:
            prefix_rejections[obstruction]+=1
            continue
        assert hi<=CAP
        pset=primes[bisect_left(primes,lo):bisect_right(primes,hi)]
        for p in pset:
            q=final(a,b,p)
            assert q is None,(prefix,p,q)
        exact_count+=len(pset)
        surviving.append([prefix,lo,hi,len(pset)])
    assert rebuilt==reported and main_count==710166160
    chunk_pattern=r"rc=0 c=6 k=6 prefix=(\[.*\]) penultimate in \[(\d+),(\d+)\] primes_tested=(\d+) solutions=0"
    chunks=defaultdict(list)
    high=0
    for line in shards:
        prefix,lo,hi,n=re.fullmatch(chunk_pattern,line.strip()).groups()
        lo,hi,n=map(int,(lo,hi,n))
        assert lo>CAP and pi(hi)-pi(lo-1)==n
        chunks[tuple(literal_eval(prefix))].append((lo,hi,n))
        high+=n
    assert set(chunks)==set(rebuilt) and high==651138643
    for prefix,parts in chunks.items():
        lo,hi=rebuilt[prefix]
        for x,y,count in sorted(parts):
            assert x==lo and y==min(hi,lo+250000000-1)
            lo=y+1
        assert lo==hi+1
    first=next(r for r in rows if r[4]==[23,29,127,144899])
    crossings=sum(lo<=CAP<hi for a,b,lo,hi,pre in rows)
    print(json.dumps(dict(log_git_blobs=fingerprints,penultimate_prefixes=len(rows),
        over_cap=len(rebuilt),crossing_cap=crossings,wholly_above=len(rebuilt)-crossings,
        shards=len(shards),main_primes=main_count,remaining_primes=high,
        distinct_prefix_prime_pairs=main_count+high,
        largest=[first[4],first[2],int(nextprime(first[2]-1)),first[3]],
        forbidden_prefixes=sum(prefix_rejections.values()),obstructing_primes=prefix_rejections,
        surviving_prefixes=surviving,exact_terminal_primes=exact_count,integer_finals=0,
        small_ranks=check_small_ranks(),positive_six_prime_control=control(primes)),separators=(",",":")))


if __name__=="__main__":
    main()
