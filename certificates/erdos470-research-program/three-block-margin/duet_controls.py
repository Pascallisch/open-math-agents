"""Direct arithmetic for Claude Duet's 325 control and the negative/equality grid controls."""
from fractions import Fraction as F
from window import certificate,divisors

def subset(weights,limit=None):
    bits=1
    for w in weights:
        bits|=bits<<w
        if limit is not None:bits&=(1<<(limit+1))-1
    return bits

def shapes(h,p):
    ds=divisors(h)
    candidates=set()
    for d in ds:
        c=F(d)
        while c>=p:
            if c<h:candidates.add(c)
            c/=p
    margins={}
    for c in candidates:
        total=F(0)
        for d in ds:
            w=F(d)
            while w>=c:w/=p
            total+=w*p/(p-1)
        margins[c]=total-c
    return margins

def check():
    H=325*9
    ds=divisors(H)
    S=sum(ds)-H
    b=subset(ds[:-1])
    assert [n for n in range(S+1) if not b>>n&1]==[2,7,11,S-11,S-7,S-2]
    D=subset(divisors(325))
    digs=(0,1,5)
    assert all(d%3==r and D>>d&1 for r,d in enumerate(digs))
    assert 3*12+5<=S-11 and 6*(S-12)>=3*S+434
    assert [e for e in range(6) if sum(divisors(325*3**e))>2*325*3**e]==[5]
    assert sum(divisors(325*3**5))-2*325*3**5==26
    print('325 times a power of three: base holes, three residue representatives and first excess 26 verified.')
    for h,p,w,F0,top in [(87,5,F(-4,5),447,4000),(93,5,F(-6,5),463,4000),(701569,163,F(0),24129,5_000_000)]:
        row=certificate(h,p,top)
        assert row['status']=='cofinite' and row['conductor']==F0
        ms=shapes(h,p);m=min(ms.values());assert m==w
        print('core',h,'prime',p,'conductor',F0,'least shape margin',m,'minimizers',[c for c in ms if ms[c]==m])
    h=701569;p=163;c=11891;ds=divisors(h)
    assert c in ds and sum(ds)==829440 and sum(ds)//(p-1)==5120
    # For this core p^2*c>h. Once exponents a>=1 all first-subtotal formulas apply.
    assert p*p*c>h
    for a in (1,2,3,8):
        n=h*p**a;cut=c*p**a
        before=sum(d*p**j for d in ds for j in range(a+1) if d*p**j<cut)
        assert n>cut and before==cut-5120
    ds_grid=[]
    for d in ds:
        while d<F0:ds_grid.append(d);d*=p
    bits=subset(ds_grid,F0-1)
    assert F0-bits.bit_count()==3594
    print('exact equality: 3594 missing grid integers, and predecessor subtotal = 11891*163^a - 5120 for a>=1.')

if __name__=='__main__':
    check()
