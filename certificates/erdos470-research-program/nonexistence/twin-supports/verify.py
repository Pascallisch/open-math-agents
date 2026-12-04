"""Rational arithmetic check of every split by the first twelve eligible twin pairs."""
from fractions import Fraction as F
from functools import cache
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
EARLY = (72,102,192,282,312,522,822,1032,1152,1452,1872,2082)
T = 4 * 10**18
K = 6
LOG_SCALE = 10**12


def positive_log_series(ratio):
    u=(ratio-1)/(ratio+1)
    assert 0 <= u <= F(1,3)
    low=2*sum(u**j/j for j in range(1,36,2))
    high=low+2*u**37/(37*(1-u*u))
    return low,high


@cache
def log_interval(value):
    ratio=F(value)
    assert ratio>=1
    k=0
    while ratio>=2:
        ratio/=2
        k+=1
    base_low,base_high=positive_log_series(F(2))
    low,high=positive_log_series(ratio)
    low+=k*base_low
    high+=k*base_high
    scaled=high*LOG_SCALE
    return F(int(low*LOG_SCALE),LOG_SCALE), F((scaled.numerator+scaled.denominator-1)//scaled.denominator,LOG_SCALE)


def tail(M):
    bans = {2:1,3:2, **{p:4 for p in M}}
    amplification=prod(F((p-1)**2,p*(p-r)) for p,r in bans.items())
    avg=sum(F(r,p)*log_interval(p)[1] for p,r in bans.items())
    denominator=log_interval(T)[0]-2*(log_interval(K)[1]+avg)
    assert denominator>0
    assert 2_000_000_000**2==T
    # The factor 3/2 is the explicit Montgomery–Vaughan large-sieve coefficient.
    main=8*(1+F(3,2*K*K))/(amplification*denominator)
    return 2*F(T,T-1)**2*(F(2,K*2_000_000_000)+F(3,T)+main)


def read_small():
    lines=(HERE/'one-billion.tsv').read_text().splitlines()
    X,n,eligible,brun_floor,scale=map(int,lines[0].split())
    assert (X,n,eligible,scale)==(10**9,3424506,684808,10**15)
    hist=[0]*(1<<len(EARLY))
    for line in lines[1:]:
        i,value=map(int,line.split())
        assert 0<=i<len(hist) and value>0 and hist[i]==0
        hist[i]=value
    for i in range(len(EARLY)):
        for subset in range(len(hist)):
            if (subset>>i)&1:
                hist[subset]+=hist[subset ^ (1<<i)]
    return X,F(brun_floor,scale),scale,hist


def run():
    X,brun_lower,scale,hist=read_small()
    maximum=F(0); maximum_mask=None; passing=0
    low_seed=log_interval(F(35,24))[1]
    for chosen in range(len(hist)):
        subset=[c for i,c in enumerate(EARLY) if (chosen>>i)&1]
        fixed=[5,7]+[p for c in subset for p in [c-1,c+1]]
        if any((p+1)%q==0 for p in fixed for q in fixed):
            continue
        passing+=1
        small=low_seed+sum(F(1,c-2)+F(1,c) for c in subset)
        small+=F(hist[len(hist)-1-chosen],scale)
        middle=F(1840518,10**6)-brun_lower
        combined=small+middle+tail(fixed)+F(1,X)
        if combined>maximum:
            maximum,maximum_mask=combined,chosen
    assert maximum < F(68931,100000) < log_interval(2)[0]
    assert maximum_mask==1975
    print('admissible masks',passing,'worst mask',maximum_mask)
    ceiling=(maximum.numerator*10**9+maximum.denominator-1)//maximum.denominator
    print('upper log index at scale 10^9',ceiling,'log 2 lower at scale 10^12',int(log_interval(2)[0]*10**12))


if __name__=='__main__':
    run()
