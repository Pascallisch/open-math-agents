"""Audit Duet's one-row digit criterion and the one-additional-divisor extension."""
from math import isqrt
from collections import Counter
def divisors(h):
    return sorted({d for i in range(1,isqrt(h)+1) if h%i==0 for d in (i,h//i)})
def is_prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))
def has(bits,x):
    return x>=0 and ((bits>>x)&1)==1
def subsets(ds):
    bits=1
    for d in ds:bits|=bits<<d
    return bits
counts=Counter();breakdown=Counter();lost=[]
for H in range(3,3001,2):
    ds=divisors(H); S=sum(ds); D=2*H-S
    if D<=0:continue
    allbits=subsets(ds)
    for q in range(3,(2*H-1)//D+1,2):
        if not is_prime(q) or H%q==0:continue
        e=S-D*q
        for b in range(1,4):
            if e>=0 and (b==1 or prev<0):
                first=e;k=b
            if e>0:
                counts['inputs']+=1
                choices=ds[:-1] if k==1 else ds
                if has(allbits,first):method='duet'
                elif any(has(allbits,first-q*t) for t in choices):method='one_extra'
                else:
                    top=subsets(choices)
                    if any(has(top,t) and has(allbits,first-q*t) for t in range(1,first//q+1)):
                        method='second_row_subset'
                    else:
                        method='unresolved';lost.append((H,q,b,first))
                counts[method]+=1;breakdown[(k,b,method)]+=1
            prev=e;e=q*e+S
print(dict(counts));print('first nonnegative level, final level, certificate',sorted(breakdown.items()));print('unresolved sample',lost[:12])
assert counts['inputs']==784 and counts['duet']==678
