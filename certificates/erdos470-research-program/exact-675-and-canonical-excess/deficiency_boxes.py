"""Independent exact search for small deficiencies with unknown ordered prime powers."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod


@lru_cache(None)
def prime(n):
    return n >= 2 and all(n % t for t in range(2,isqrt(n)+1))


@lru_cache(None)
def index(p,e):
    if e is None:
        return Fraction(p,p-1)
    return Fraction(p**(e+1)-1,p**e*(p-1))


def search(core, core_sigma, number, target, first):
    counts=Counter()
    hits=set()
    # Each axis is (prime, minimum exponent, exponent already fixed).
    def visit(axes, unknown):
        counts['states']+=1
        floor_size=core*prod(p**e for p,e,locked in axes)
        lo=Fraction(core_sigma,core)*prod(index(p,e) for p,e,locked in axes)
        if lo >= 2:
            return
        hi=Fraction(core_sigma,core)*prod(index(p,e if locked else None) for p,e,locked in axes)
        open_axes=[i for i,row in enumerate(axes) if not row[2]]
        if not unknown and not open_axes:
            if (2-lo)*floor_size==target:
                hits.add(tuple((p,e) for p,e,locked in axes))
            return
        assert hi != 2
        if hi<2:
            if not unknown and (2-hi)*floor_size>target:
                return
            if unknown:
                start = axes[-1][0]+1 if axes else first
                def too_large(t):
                    return (2-hi*index(t,None)**unknown)*floor_size*t**unknown>target
                low,high=start,2*start
                while not too_large(high):
                    high*=2
                while low<high:
                    mid=(low+high)//2
                    if too_large(mid):
                        high=mid
                    else:
                        low=mid+1
                for p in range(start,high):
                    if prime(p) and core%p:
                        visit(axes+((p,1,False),),unknown-1)
                return
        assert open_axes
        if not unknown and len(open_axes)==1:
            i=open_axes[0]
            p,e,_=axes[i]
            w=floor_size//p**e
            S=lo*floor_size/((p**(e+1)-1)//(p-1))
            assert S.denominator==1
            # Independently iterate the deficiency recurrence until it reaches
            # or passes the target. It is monotone with nonzero first difference.
            sigma_w=S.numerator
            deficiency=(2-lo)*floor_size
            assert deficiency.denominator==1
            val=deficiency.numerator
            change=(p-1)*val-sigma_w
            assert change
            while (val-target)*change < 0:
                val+=change
                change*=p
                e+=1
            if val==target:
                hits.add(tuple((q,e if j==i else f) for j,(q,f,_) in enumerate(axes)))
            counts['recurrences']+=1
            return
        i=min(open_axes,key=lambda j:axes[j][0]**(axes[j][1]+1))
        p,e,_=axes[i]
        for new in ((p,e,True),(p,e+1,False)):
            visit(axes[:i]+(new,)+axes[i+1:],unknown)
    visit((),number)
    return dict(counts),sorted(hits)


if __name__=='__main__':
    for total in (2,3):
        counts,hits=search(675,1240,total,10,13)
        print(total,'fresh prime powers;',counts,'solutions',hits)
        assert not hits
    # Relatively small synthetic target from a genuine odd deficient integer.
    # The computed recurrence visits the planted exponent in the allowed range.
    counts,hits=search(1,1,1,5,3)
    assert ((3,2),) in hits
    print('Planted 3², deficiency 5: recovered.')
    planted=((13,1),(151,1),(233,1))
    assert 2*675*13*151*233-1240*14*152*234==1170
    assert planted in search(675,1240,3,1170,13)[1]
    print('Planted three-prime extension, deficiency 1170: recovered.')
