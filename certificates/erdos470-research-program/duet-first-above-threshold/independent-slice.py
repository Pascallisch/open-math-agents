"""Replay Claude Duet S with at most three q digits, not a scan through all digits.

All bitsets, q/r primes, candidate excesses and quotients are independently made.
Only the first three rows of C*q*r are used. This is not a restored-full-center test.
"""
from math import isqrt
import numpy as np
from sympy import primerange
C=3*5*7*89*97
divs=[i for i in range(1,isqrt(C)+1) if C%i==0]
divs=divs+[C//i for i in divs[::-1] if i*i!=C]
S=sum(divs);s=S-C;L=s-183
assert (C,S,s,L)==(906465,1693440,786975,786792)
bits=1
for d in divs: bits|=bits<<d
Y=np.unpackbits(np.frombuffer(bits.to_bytes((S+8)//8,'little'),dtype=np.uint8),bitorder='little')[:S+1].astype(bool)

def in2(w,q):
    z=w//q; ans=np.zeros(w.shape,dtype=bool)
    assert 3*q>S
    for j in range(3):
        b=z-j;a=w-q*b
        ok=(0<=b)&(b<=S)&(0<=a)&(a<=S)
        ans[ok]|=Y[b[ok]]&Y[a[ok]]
    return ans

allpr=np.array(list(primerange(L+1,787290+L+1)),dtype=np.int64)
first=[]; all_bad=[]
for q0 in allpr[allpr<=787290]:
    q=int(q0)
    Fmax=q*(184+(q-L+1)//2)+92*(L+1)
    e=np.arange(1,Fmax//210+1,dtype=np.int64)
    targets=210*e[np.gcd(e,42)==1]
    holes=targets[~in2(targets,q)]
    rs=allpr[(allpr>q)&(allpr<=q+L)]
    bad=[]
    for E in holes:
        rs_uncovered=rs.copy()
        for b in range(1,int(E)//int(rs[0])+1):
            if not Y[b]:continue
            rs_uncovered=rs_uncovered[~in2(E-b*rs_uncovered,q)]
            if not rs_uncovered.size:break
        if rs_uncovered.size:bad.append([int(E),rs_uncovered.size])
    if q<=787123:
        assert not bad,(q,bad)
        first.append((q,rs.size,targets.size,holes.size))
    all_bad.append((q,bad))
assert len(first)==27
assert (787217,[[787290,56344],[1693650,18]]) in all_bad
print("Theorem S q count",len(first),"pair count",sum(x[1] for x in first))
print("Exact admissible E tests",sum(x[2] for x in first),"initial q-only holes",sum(x[3] for x in first))
print("All residual r/E counts beyond the slice:")
for q,bad in all_bad:
    if bad:print(q,bad)
# 787290 is genuinely not a subset sum if every fresh prime exceeds it:
# its positive complement S-787290 is below C, but the target itself is
# above s, below C, and hence uses neither only proper C divisors nor C.
assert s<787290<C and np.gcd(787290//210,42)==1
