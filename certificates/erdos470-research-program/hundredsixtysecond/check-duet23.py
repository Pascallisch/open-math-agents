"""Independent rational cutoff and full-center base cover for Claude Duet 23."""
from fractions import Fraction as Q
from itertools import product
from math import prod
Y = 906465
fixed=(5,7,89,97)
F=92
def divs(f):
    return sorted(prod(p**a for (p,_),a in zip(f,ex)) for ex in product(*(range(e+1) for _,e in f)))
def verify_base(f, expected_excess=None):
    ds=divs(f); n=ds[-1]; s=sum(ds[:-1]); bits=1
    for x in ds[:-1]: bits|=bits<<x
    if expected_excess is None:
        missing=((1<<(s+1))-1)^bits
        assert not missing & (missing>>1)
        h=[i for i in range(F) if (missing>>i)&1]
        assert h==[2,14,17,70,73,85,88,91]
        assert (missing>>F)&((1<<(s-2*F+1))-1)==0
        return
    assert s-n==expected_excess
    rep=[5,89,4365,60431]
    assert sum(rep)==expected_excess and set(rep)<set(ds[:-1])
verify_base([(3,1),*((q,1) for q in fixed)])
verify_base([(3,2),*((q,1) for q in fixed)],64890)
U=Q(4,3)*prod(Q(q,q-1) for q in fixed)
assert U==Q(302155,152064) < 2
counts=[]; sharp=[]; ranks=[]
for p in fixed:
    others=[q for q in fixed if q!=p]
    m0=3*prod(others)
    i0=Q(4,3)*prod(Q(q+1,q) for q in others)
    K=((p+1)*i0-p-Q(183,m0))/(p*p)
    assert K>0
    R=(1/K).__floor__()
    assert K*(R+1)>1
    def cap(q):
        e=1
        while q**(e+1)<=R:e+=1
        return e
    caps=tuple(cap(q) for q in others)
    sharp.append(prod(caps))
    # Replay Duet's conservative, larger box as well as checking the sharper cap.
    def duet_cap(q):
        e=0
        while q**(e+1)<=R+1:e+=1
        return e+1
    expanded=tuple(duet_cap(q) for q in others)
    assert all(c<=d for c,d in zip(caps,expanded))
    rows=[]
    for ex in product(*(range(1,t+1) for t in expanded)):
        ds=divs([(3,1),*zip(others,ex)])
        m=ds[-1]; S=sum(ds); pre=0
        for x in ds[:-1]:
            r=m//x
            assert m%x==0
            assert p*p*(x-pre)<=p*(S-m)+S-183
            if r<=R:
                assert Q(x-pre,m)==Q(1,r)+sum(Q(1,t) for t in ds[1:] if t<=r)-Q(S-m,m)
            pre+=x
        rows.append((m,ex))
    counts.append(len(rows))
    f=[(3,1),*((q,2 if q==p else 1) for q in fixed)]
    base=divs(f); Yp=base[-1]; Dp=2*Yp-sum(base)
    rank=Q(Dp*(Yp-Dp-183),4*Yp).__floor__()+1
    ranks.append(rank);print(p,'R',R,'sharp caps',caps,'independent replay checks',len(rows),'one-step',Yp,Dp,'rank',rank)
assert counts==[1,2,18,18]
assert sharp==[1,1,4,4]
assert ranks==[73319,140805,2304719,2512480]
assert sum((35,25,7,3))==70
print('All 39 reported cap patterns independently replayed, and a 10-pattern cap suffices.')
