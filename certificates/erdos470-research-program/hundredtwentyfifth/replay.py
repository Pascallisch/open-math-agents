"""Check finite controls for the scaled-row proof and two-singleton seam criterion."""
from math import isqrt


def prime(p):
    return p > 1 and not any(p%d==0 for d in range(2,isqrt(p)+1))


def divisors(factors):
    ds=[1]
    for p,a in factors.items():
        ds=[d*p**j for d in ds for j in range(a+1)]
    return sorted(ds)


def proper_sumsets(ds, limit=None):
    bits=1
    mask=None if limit is None else (1<<(limit+1))-1
    for d in ds[:-1]:
        if limit is None or d<=limit:
            bits |= bits<<d
            if mask is not None:
                bits &= mask
    return bits


for a in range(3,6):
    for c in (1,3,5):
        ds=divisors({3:a,5:c}); s=sum(ds[:-1]); assert s%3==0
        raw=proper_sumsets(ds).to_bytes((s+8)//8,'little')
        assert all(raw[x//8]>>(x%8)&1 for x in range(0,s+1,3))
print('nine actual lattice-complete controls checked')


def q_range(m,p):
    # e>0 requires strict inequality in the exact linear upper bound.
    top=((m-1)*(p+1)-1)//(p-m+1)
    return range(p+2,top+1,2)


def seam_parameters(m,p,q):
    S=2*m-2; L=p*(m-2)+S
    e=2*((m-1)*(p+1)-(p-m+1)*q)
    assert e>0
    j=lambda x:L<x<m*p
    ok_low=e<q and (2*q+1)%p==0
    ok_high=e>=q and ((j(e) and (e-q-m+1)%p==0) or (j(e-q) and (e-m+1)%p==0))
    return e,ok_low,ok_high


tests=0
for m in range(9,44,2):
    S=2*m-2
    Y=[x for x in range(S+1) if x!=m-1]
    for p in (p for p in range(m+2,2*m,2) if prime(p)):
        B={y+p*k for y in Y for k in Y}
        L=p*(m-2)+S
        expect={x for x in range(m*p+L+1) if (x<=L or x>=m*p) and (x-m+1)%p}
        assert B==expect
        nh=0
        for q in q_range(m,p):
            if not prime(q):continue
            e,low,high=seam_parameters(m,p,q)
            assert (e not in B and e-q not in B)==(low or high)
            nh+=high
            tests+=1
        assert nh<=2
print('formal normalized test cells checked:',tests)


M=315; G=3; m=M//G
f0={3:2,5:1,7:1}
ds=divisors(f0); s=sum(ds[:-1]); assert s//G==m-2
bits=proper_sumsets(ds)
assert all(bits>>x&1 for x in range(0,s+1,3))
total=low_ct=high_ct=0
for p in (p for p in range(m+2,2*m,2) if prime(p)):
    for q in q_range(m,p):
        if not prime(q):continue
        total+=1
        e,low,high=seam_parameters(m,p,q)
        if not (low or high):continue
        low_ct+=low; high_ct+=high
        E=G*e
        ds=divisors(f0|{p:1,q:1})
        assert sum(ds)-2*ds[-1]==E
        if not (proper_sumsets(ds,E)>>E&1):
            raise RuntimeError(f'UNVERIFIED ODD WEIRD CANDIDATE: {M=} {p=} {q=} {E=} {ds[-1]=}')
print('actual M=315:',total,'abundant pairs;',low_ct,'low and',high_ct,'high filters survive; all semiperfect')
