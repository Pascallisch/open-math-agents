"""Exact selected-sum models for the stationary two-prime proof."""
from itertools import product

def geometric(p, e):
    return (p**(e+1)-1)//(p-1)

def merge(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if not result or result[-1][1]+1 < lo:
            result.append([lo,hi])
        else:
            result[-1][1]=max(result[-1][1],hi)
    return result

def contains(value, intervals):
    return any(lo<=value<=hi for lo, hi in intervals)

def models():
    checked_groups = 0
    checked_powers = 0
    checked_shifts = 0
    for gamma,w0,w,u in product((19,21),(5,7),(673,803),(3,5,7)):
        W0,W=gamma*w0,gamma*w
        s0,s=W0-gamma,W-gamma
        L=W0+7
        p=2*w+u
        q=(p-u)*(p-1)//u-1
        g=p-u-1
        assert gamma*u+2*(L+gamma)<p and 2*q<p*p
        # This selected additive profile is a test object, not a claim of an arithmetic W.
        old=set(range(s0+1))-{2,5,6,s0-6,s0-5,s0-2}
        anchored=old|{W0+i for i in (0,1,3,4,7)}|set(range(L,s-L+1))
        proper=anchored|{s-i for i in anchored}
        full=proper|{W+i for i in proper}
        high=gamma*g
        endpoints={w0,w-w0,w,w+w0,2*w-w0}
        assert [v for v in range(0,high+1,gamma) if v not in full]==[]
        assert {b//gamma for a,b in zip(sorted(full),sorted(full)[1:]) if b-a>3}==endpoints
        assert all(0<=v<=high for v in full)
        intervals=merge((p*y+L,p*y+s-L) for y in full)
        assert len(intervals)==6
        fringes=[(0,intervals[0][0]-1),(intervals[-1][1]+1,high*(p+1))]
        holes=fringes+[(previous[1]+1,following[0]-1) for previous,following in zip(intervals,intervals[1:])]
        assert max(b-a for a,b in holes)<q
        alphas=(0,1,3,4,7,8,9,10)
        for t in range(g+1):
            for j in range(1,u+1):
                H=p*t-j
                if H<0:
                    continue
                as_two_full=any(gamma*t-k in full and k*p-gamma*j in full for k in range(1,gamma))
                assert as_two_full == (t not in endpoints)
                if t in endpoints and t !=w0:
                    if gamma*H>=10*q:
                        assert any(contains(gamma*H-v*q,intervals) for v in alphas)
                    else:
                        assert any(gamma*H-v*q>=0 and contains(gamma*H-v*q,intervals) for v in alphas)
                checked_groups+=1
        l=p*w0
        h=g*(p+1)
        mus=[i for i in range(w//2+1) if all(i*gamma+v in full for v in alphas)]
        assert set(range(w//2+1)) - set(mus) <= {w0-1}
        grid=merge((l+i*q,h+i*q) for i in mus)
        assert len(grid)==1 and grid[0][0]==l
        upper=grid[0][1]
        for j in range(2,9):
            assert upper-l+1>=p**j
            upper+=g*p**j
            assert upper-l+1>=q*p**(j-1)
            upper+=g*q*p**(j-1)
            assert upper-l+1>=p**(j+1) and upper>=g*geometric(p,j)
            checked_powers+=1
        checked_shifts+=len(mus)
    print("exact synthetic five-gap normalized tests",checked_groups)
    print("attainable correlated q-row shifts",checked_shifts,"higher-row joins",checked_powers)

def arithmetic():
    total=0
    for p,q,u in product((107,241,397),(421,1061,2017,13381),(3,5,9)):
        w=(p-u)//2
        g=2*w-1
        J=(p-u)*(p-1)-u*q
        for a,b in product(range(1,8),repeat=2):
            Da=u*geometric(p,a-1)+1
            t=2*w*p**a-Da*q
            H=g*geometric(p,a)*geometric(q,b)-2*w*p**a*q**b
            assert (p-1)*t==J*p**a-g*q
            assert H==t*geometric(q,b-1)-Da
            assert H*(p-1)*(q-1)==J*p**a*q**b-g*(p**(a+1)+q**(b+1)-1)
            total+=1
    print("independent exact stationary saturation identities",total)
    for z0,z in product(range(1,60,2),repeat=2):
        if z0%3 and z%3:
            w0,w=11011*z0**2,11011*z**2
            for u in (3,5):
                quotient,rest=divmod((2*w+u)*(2*w-w0),u+1)
                assert rest and quotient%2==0
    print("u=3,5 parity obstruction checked across square fixtures")

models()
arithmetic()
