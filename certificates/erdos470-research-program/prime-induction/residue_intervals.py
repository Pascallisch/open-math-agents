"""Exact interval comparison for a fresh-prime step without scanning its residues."""
from math import isqrt

def merge(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if lo > hi:
            continue
        if result and result[-1][1]+1 >= lo:
            result[-1] = result[-1][0], max(result[-1][1], hi)
        else:
            result.append((lo,hi))
    return result

def digit_slice(intervals, p, r):
    return merge([(-((r-a)//p), (b-r)//p) for a,b in intervals])

def translate_sums(left,right):
    return merge([(a+c,b+d) for a,b in left for c,d in right])

def certify(c, p, proper, desired):
    """Return a mismatched total or None. Assumes the proper intervals of c are exact."""
    full = merge(proper+[(c+a,c+b) for a,b in proper])
    starts = {0}
    for a,b in full+desired:
        starts.update((a%p,(b+1)%p))
    for r in sorted(starts):
        actual = translate_sums(digit_slice(full,p,r), proper)
        wanted = digit_slice(desired,p,r)
        if actual != wanted:
            endpoints = {x for lo,hi in actual+wanted for x in (lo,hi+1)}
            for x in sorted(endpoints):
                if any(a<=x<=b for a,b in actual) != any(a<=x<=b for a,b in wanted):
                    return r+p*x
            raise AssertionError('different canonical interval lists')
    return None

def is_covered(c,p,proper,x):
    full=merge(proper+[(c+a,c+b) for a,b in proper])
    j,r=divmod(x,p)
    return any(a<=j<=b for a,b in translate_sums(digit_slice(full,p,r),proper))

def g_shape(s):
    holes = sorted({v for v in (2,s-2) if 0<=v<=s})
    return merge([(l+1,h-1) for l,h in zip([-1]+holes,holes+[s+1])])

def proper_sums(n):
    ds = sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})[:-1]
    bits = 1
    for d in ds:
        bits |= bits<<d
    hi=sum(ds)
    # Direct bitset oracle is used only on the small reproduction cases.
    intervals=[]
    for x in range(hi+1):
        if bits & 1:
            if intervals and x==intervals[-1][1]+1:
                intervals[-1]=(intervals[-1][0],x)
            else:
                intervals.append((x,x))
        bits >>= 1
    return intervals

def replay():
    tested = failures = 0
    for c in range(3,90):
        proper=proper_sums(c)
        for p in (2,3,5,7,11,17):
            if c%p==0:
                continue
            truth=proper_sums(c*p)
            s=truth[-1][1]
            assert certify(c,p,proper,truth) is None
            w=certify(c,p,proper,g_shape(s))
            assert (w is None)==(truth==g_shape(s))
            if w is not None:
                assert (any(a<=w<=b for a,b in truth) != any(a<=w<=b for a,b in g_shape(s)))
                failures+=1
            assert is_covered(c,p,proper,c*p)==any(a<=c*p<=b for a,b in truth)
            tested+=1
    assert not is_covered(14,5,proper_sums(14),70)
    c,p=15015,16139
    proper=g_shape(17241)
    s=c+17241+p*17241
    assert not is_covered(c,p,proper,3*p-1)
    assert certify(c,p,proper,g_shape(s)) is not None
    # No table allocation dependent on p: even a candidate with a thousand-digit scale is cheap.
    p_large=(1<<4423)-1
    assert certify(c,p_large,proper,g_shape(c+17241+p_large*17241)) is not None
    print('exact fresh-prime checks',tested,'failed G predictions identified',failures)
    print('even weird control 70; 1155-family interior hole',3*p-1,'; 4423-bit scaling control passed')

if __name__=='__main__':
    replay()
