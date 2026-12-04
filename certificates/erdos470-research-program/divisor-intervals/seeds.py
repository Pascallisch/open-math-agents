"""Direct checks of the fringe decision and inductive certificates for witness windows."""
from itertools import product
from math import gcd
from fractions import Fraction
from pathlib import Path
from runpy import run_path

model = run_path(str(Path(__file__).with_name('fringe.py')))


def factors(n):
    return [d for d in range(1,n+1) if n%d == 0]


def subset_bits(weights, limit=None):
    b = 1
    mask = None if limit is None else (1<<(limit+1))-1
    for w in weights:
        if mask is None:
            b |= b<<w
        elif w <= limit:
            b = (b | (b<<w)) & mask
    return b


def layer(p,h,a,proper=True):
    n=h*p**a
    return sorted(b*p**j for b in factors(h) for j in range(a+1)
                  if not proper or b*p**j<n)


def holes(bits, total):
    return [j for j in range(total//2+1) if not (bits>>j)&1]


def seed(p,h,a,F,proper=True):
    base=factors(h)
    dmask=subset_bits(base)
    digitrows=[[x for x in range(r,sum(base)+1,p) if (dmask>>x)&1] for r in range(p)]
    if not all(digitrows):
        return False
    width=max((y-x for row in digitrows for x,y in zip(row,row[1:])),default=0)
    layer_a=layer(p,h,a,proper)
    total=sum(layer_a)
    length=total-2*F+1
    if length<=0 or p*length<width or total-F<p*F+max(row[0] for row in digitrows)-1:
        return False
    mask=(1<<length)-1
    return (subset_bits(layer_a)>>F)&mask==mask


def numeric_audit():
    nfinite=ninf=shapes_seen=fail_shapes=0
    for p,h in product((2,3,5,7),range(1,121)):
        if gcd(h,p)>1:
            continue
        ds=factors(h)
        f,unused=model['grid_conductor'](p,ds)
        if f is not None:
            nfinite+=1
            D=model['digit_sums'](ds)
            budget=max(min(v for v in D if v%p==r) for r in range(p))
            end=max(1,p*f+budget)
            ws=[]
            for d in ds:
                x=d
                while x<=end:
                    ws.append(x)
                    x*=p
            bits=subset_bits(ws,end)
            assert bits>>f == (1<<(end-f+1))-1
            assert f==0 or not ((bits>>(f-1))&1)
        else:
            ninf+=1
        a=1
        while p**a<=h*p:
            a+=1
        for proper in (False,True):
            ws=layer(p,h,a,proper)
            direct={Fraction(x,p**a):sum(y for y in ws if y<x)
                    for x in ws if x>=p**(a+1)}
            mass=dict(model['shapes'](p,h,proper))
            assert set(direct)==set(mass)
            for c,pred in direct.items():
                assert pred==p**a*mass[c]-Fraction(sum(ds),p-1)
                if mass[c]<=c:
                    assert pred+1<c*p**a
                    fail_shapes+=1
                shapes_seen+=1
    print('coprime (p,h) for h<=120: finite/infinite grid complements',nfinite,ninf,
          'shape totals checked',shapes_seen,'nonpositive shapes',fail_shapes)


def kernels():
    for h,first,fringe in [(35,3,[2]),(175,2,[2]),(245,2,[2]),
                           (275,3,[2,7,22]),(325,5,[2,7,11]),
                           (55,2,[2,7,22]),(65,3,[2,7,11])]:
        F=fringe[-1]+1
        ds=layer(3,h,first)
        assert holes(subset_bits(ds),sum(ds))==fringe and seed(3,h,first,F)
        base_full=layer(3,h,first,False)
        full_ok=seed(3,h,first,F,False)
        if h not in (55,65):
            assert full_ok and holes(subset_bits(base_full),sum(base_full))==fringe
        if h in (55,65):
            assert not full_ok and gcd(3,h)==1 and sum(factors(h))%3==0
            prev=layer(3,h,first-1)
            previous=holes(subset_bits(prev),sum(prev))
            assert all(g%3 for g in fringe+previous)
            print('rough family',h,'previous proper gaps',previous,
                  'from exponent',first,'permanent low holes',fringe)
        assert h*3**first>=F and 3**(first+1)>=F
        print('p=3 h',h,'finite induction at',first,'F',F,'proper/full',True,full_ok)
    assert model['grid_conductor'](7,factors(15))[0] is None
    for a in range(1,7):
        target=(5*7**a-1)//2
        assert not subset_bits(layer(7,15,a),target)>>target&1
    # An odd abundant first height with an internal positive gap above the conductor.
    assert seed(3,35,3,3)
    h=1304065
    small=layer(3,h,1)
    # h is squarefree 5·7·19·37·53; avoid a potentially enormous exhaustive mask.
    assert 4*sum(factors(h))>6*h and sum(factors(h))<2*h
    assert sum(small)-3*h==55290 and 9 not in small
    assert all(not ((subset_bits(small,17)>>v)&1) for v in (14,17))
    print('moving-hole negative control: 7,15; first-abundant control: 3912195 omits 14,17')


if __name__=='__main__':
    numeric_audit()
    kernels()
