#!/usr/bin/env python3
"""One targeted actual-E check of raw core interval packing."""
from math import prod,isqrt
f={3:2,5:2,17:1,19:1,277:1}
for p in f:assert all(p%d for d in range(2,isqrt(p)+1))
N=prod(p**a for p,a in f.items())
sig=prod(sum(p**j for j in range(a+1)) for p,a in f.items());E=sig-2*N
assert (N,E)==(20130975,70290)
for p,a in f.items():
 old=sum(p**j for j in range(a+1));new=sum(p**j for j in range(a))
 assert sig//old*new<2*(N//p)
D=2*225-403
assert D==47 and 225%D!=0
V={0}
for d in (1,3,5,9,15,25,45,75,225):V|={v+d for v in V}
assert all(v in V for v in range(68,111))
reserve=[3,5,9,225]; X=[25,45]; Y=[3,25,75]; unit=[9,25,75]
w=[277*d for d in reserve]+[17*d for d in X]+[19*d for d in Y]+unit
assert len(w)==len(set(w))==12 and all(d<N and N%d==0 for d in w) and sum(w)==E
assert 277*sum(reserve)==67034 and sum(X)==70 and sum(Y)==103 and sum(unit)==109
print('N',N,'sigma',sig,'actual E',E,'all five prime deletions deficient')
print('K 225, deficiency',D,'does not divide K; U(K) contains [68,110]')
print('reserve',67034,'asymmetric band [69550,71104], actual target',E)
print('12 distinct proper divisors',*w)
