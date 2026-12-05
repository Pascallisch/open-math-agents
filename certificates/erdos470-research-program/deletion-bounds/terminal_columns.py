"""Certified candidate polynomials for an exterior prime in two terminal families.

Every polynomial is stored by its coefficients in descending order. Comparisons
certify their signs at every p >= the minimum feasible base in the row.
"""
from itertools import combinations
from math import gcd, isqrt

def add(f,g):
    return tuple(a+b for a,b in zip(f,g))

def times(k,f):
    return tuple(k*a for a in f)

def constant(k):
    return (0,0,k)

def plus(f,c):
    return add(f,constant(c))

def val(f,p):
    a,b,c=f
    return (a*p+b)*p+c

def sign(f,bottom):
    # Taylor coefficients in nonnegative variable p-bottom.
    a,b,c=f
    value=val(f,bottom)
    coeffs=[value,b+2*a*bottom,a]
    if all(q>=0 for q in coeffs) and value>0:
        return 1
    if all(q<=0 for q in coeffs) and value<0:
        return -1
    if not any(coeffs):
        return 0
    raise ValueError(('order not constant by certificate',f,bottom,coeffs))

def lattice(d):
    # W = p - 2 for d=1, W = p+2 for d=2.
    p=(0,1,0)
    bottom=677 if d==1 else 673
    w=plus(p,-2 if d==1 else 2)
    s=plus(w,-d)
    S=add(s,w)
    T=add((S[1],S[2],0),S)
    def cmp(f,g):
        return sign(add(f,times(-1,g)),bottom)
    def absent(f,collection):
        return all(cmp(f,g)!=0 for g in collection)
    def inrange(f,high):
        return cmp(f,constant(0))>=0 and cmp(f,high)<=0
    def residue(f):
        assert f[0]==0 and abs(f[2])<bottom
        return plus(p if f[2]<0 else constant(0),f[2])
    def shift(f):
        assert f[0]==0
        return (f[1],f[2],0)
    holes=set()
    for f in [2,7,11,22]:
        holes.update([constant(f),plus(s,-f),plus(w,f),plus(S,-f)])
    for i in range(1,d):
        holes.add(plus(s,i))
    assert all(absent(plus(h,1),holes) for h in holes)
    columns={residue(h) for h in holes}
    if d==1:
        columns.update(plus(p,i) for i in range(-4,0))
    missing=set()
    for x in columns:
        indices=[i for i in range(3) if cmp(add(x,times(i,p)),S)<=0]
        digits=[i for i in indices if absent(add(x,times(i,p)),holes)]
        assert digits
        lo=digits[0]
        cap=plus(S,indices[-1])
        ys={plus(h,lo) for h in holes}
        ys.update(constant(i) for i in range(lo))
        ys.update(plus(S,i) for i in range(lo+1,indices[-1]+1))
        for y in ys:
            if inrange(y,cap) and all(not inrange(plus(y,-i),S) or not absent(plus(y,-i),holes) for i in digits):
                missing.add(add(x,shift(y)))
    assert all(add(T,times(-1,f)) in missing for f in missing)
    for a,b in combinations(missing,2):
        assert cmp(a,b)!=0
    # p and the new prime r are fresh; W is an odd multiple of 675.
    trial=677 if d==1 else 673
    eligible={f for f in missing if cmp(f,p)>0 and gcd(val(f,trial),30)==1 and f[2]!=0}
    def polynomial_composite(f):
        a,b,c=f
        if gcd(gcd(abs(a),abs(b)),abs(c))>1 and val(f,bottom)>max(abs(a),abs(b),abs(c)):
            return True
        if a<=0:
            return False
        disc=b*b-4*a*c
        if disc<0 or isqrt(disc)**2!=disc:
            return False
        # (2ap+b-v)(2ap+b+v)=4a f(p). If both positive
        # factors exceed 4a, a prime f(p) could divide neither:
        # a factor divisible by f(p) would leave the other <=4a.
        return 2*a*bottom+b-isqrt(disc)>4*a
    eligible={f for f in eligible if not polynomial_composite(f)}
    # Team Nonexistence's transfer theorem. For r beyond the certified floor
    # p S /(46+3d), at most 54 multiples fit into T=S(p+1).
    E=add(S,times(-d,p))
    final=set()
    for f in eligible:
        if cmp(times(46+3*d,f),shift(S))<=0:
            continue
        assert cmp(times(54,f),T)>0
        for k in range(1,54):
            z=times(k,f)
            if cmp(z,T)>0:
                break
            e=plus(E,k)
            if inrange(e,S) and absent(e,holes) and absent(z,missing):
                break
        else:
            raise AssertionError('multiple bound')
        if cmp(z,T)>0:
            final.add(f)
    return p,w,S,T,missing,eligible,final

if __name__=='__main__':
    for d in (1,2):
        p,w,S,T,missing,eligible,final=lattice(d)
        print('d',d,'full-profile holes',len(missing),'after simple primality filters',len(eligible),'surviving prime forms',len(final))
        print(sorted(final))
