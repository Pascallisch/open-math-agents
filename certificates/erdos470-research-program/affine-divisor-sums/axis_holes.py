"""Count missing proper-divisor sums on a prime-power axis after its fringes stabilize."""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt

def divisors(h):
    left = [d for d in range(1, isqrt(h) + 1) if h % d == 0]
    return sorted(set(left + [h // d for d in left]))

def power_sum(weights):
    bits = 1
    for w in weights:
        bits |= bits << w
    return bits

def subtotals(weights):
    values = {0}
    for w in weights:
        values |= {v+w for v in values}
    return sorted(values)

@dataclass
class Axis:
    scale: int
    floor_total: int
    constant: Fraction
    starts: list

    @property
    def width(self):
        return (self.floor_total + self.constant) / self.scale

    def breaks(self):
        return [(Fraction(u,self.scale), Fraction(v,self.scale)) for u,v in zip(self.starts, self.starts[1:])
                if v-u >= self.width*self.scale]

    def law(self, missing):
        split = self.breaks()
        slope = sum((v-u-self.width for u,v in split), Fraction())
        intercept = len(split)*(self.constant-1) + 2*(len(split)+1)*missing
        return slope, intercept

    def accepts(self,h):
        target = h*self.scale
        return any(z <= target < z+self.floor_total+self.constant for z in self.starts)

def parameters(h,p):
    # Freeze all upper divisor layers by working at a height with scale*c > h.
    ds = divisors(h)
    assert h>1 and h%p and p>=2 and all(p%j for j in range(2,isqrt(p)+1))
    c = min(h,p)
    scale = 1
    powers = [1]
    while scale*c <= h:
        scale *= p
        powers.append(scale)
    weights = sorted(d*q for q in powers for d in ds if d*q != h*scale)
    upper = [v for v in weights if v>=scale*c]
    floor_total = sum(weights)-sum(upper)
    return Axis(scale,floor_total,Fraction(sum(ds),p-1),subtotals(upper))

def grid(h,p,limit):
    weights = []
    for d in divisors(h):
        x=d
        while x<=limit:
            weights.append(x)
            x*=p
    total=1
    mask=(1<<(limit+1))-1
    for w in weights:
        total=(total | total<<w)&mask
    return mask ^ total

def conductor(h,p,limit):
    ds=divisors(h)
    digits=power_sum(ds)
    smallest=[]
    for r in range(p):
        choice=next((v for v in range(r,sum(ds)+1,p) if digits>>v&1),None)
        if choice is None:return None
        smallest.append(choice)
    holes=grid(h,p,limit)
    first_full=holes.bit_length()
    if max(p*first_full+s-p for s in smallest)>limit:return None
    return first_full,holes.bit_count()

def exact_carries(h,p):
    ds=divisors(h)
    top=power_sum(ds[:-1])
    # Enumerate legal raw digits by residue once and explore reachable carries.
    raw=power_sum(ds)
    S=sum(ds)
    by_residue=[[d for d in range(r,S+1,p) if raw>>d&1] for r in range(p)]
    layer={0}
    reached={0}
    depth=0
    while layer:
        if any(c<=h and top>>(h-c)&1 for c in layer):return depth
        new={(c+d)//p for c in layer for d in by_residue[-c%p]}-reached
        assert all(0<=x< Fraction(S,p-1) for x in new)
        reached.update(new)
        layer=new
        depth+=1
    return None

def certified_height(h,p,axis,F):
    ds=divisors(h)
    c=min(h,p)
    # Past h*p^(j-1) every grid weight is a multiple of P=p^j.
    P=1
    while P<max(1,F):P*=p
    cut=max(2*F+2,h*(P//p) if P>1 else h)
    def successor(d):
        while d<=cut:d*=p
        return d
    first=min(successor(d) for d in ds)
    before=0
    for d in ds:
        while d<first:
            before+=d
            d*=p
    C=max(F,before-first+1)
    diffs=[Fraction(v-u,axis.scale) for u,v in zip(axis.starts,axis.starts[1:])]
    overlap=[axis.width-d for d in diffs if d<axis.width]
    a=0
    power=1
    while True:
        width=power*axis.width-axis.constant
        if (power>=axis.scale and c*power>first and width>=max(2*F,2*C-1)
                and (not diffs or power*min(diffs)>=F)
                and (not overlap or power*min(overlap)>=axis.constant+2*F-1)):
            return a
        power*=p
        a+=1

def direct_count(h,p,a):
    weights=[d*p**j for d in divisors(h) for j in range(a+1) if (d,j)!=(h,a)]
    return sum(weights)+1-power_sum(weights).bit_count()

def examples():
    cases=[(35,3,1000),(55,3,1000),(65,3,2000),(87,5,4000),(93,5,4000),
           (174,23,4000),(15,2,2000),(6,7,1000),(701569,163,5_000_000)]
    for h,p,limit in cases:
        F,G=conductor(h,p,limit)
        axis=parameters(h,p)
        a0=certified_height(h,p,axis,F)
        slope,intercept=axis.law(G)
        verified=[]
        if h!=701569:
            a=a0
            while h*p**a <= 12_000_000 and len(verified)<3:
                assert direct_count(h,p,a)==slope*p**a+intercept,(h,p,a)
                verified.append(a)
                a+=1
        print(f'h={h} p={p} F={F} grid_holes={G} breaks={len(axis.breaks())} slope={slope} intercept={intercept} a>={a0} direct_heights={verified}',flush=True)
        if h==701569:
            assert len(axis.starts)==8192 and len(axis.breaks())==8 and slope==0 and intercept==105644

if __name__=="__main__":
    examples()
