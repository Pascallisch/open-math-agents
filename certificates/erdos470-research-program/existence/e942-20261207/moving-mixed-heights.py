"""Recover both moving heights and the large terminal in the rank-nine frontier."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from sys import argv, stdin

helpers = run_path(str(Path(__file__).with_name("moving-prefix-heights.py")))
recover = helpers["recover"]
shift = 157


@cache
def block(p, e):
    return (p**(e + 1) - 1) // (p - 1)


def admissible(p, h):
    if p == 317:
        return h >= 4 and h % 2 == 0 and h % 3 != 2
    return h >= 2 and (h % 2 == 0 if p % 3 == 2 else h % 3 == 0)


def fixed(A, B, r, q, counts, original=True):
    heights = {317: 4, r: 2}
    rows = recover(A * (q + 1), B * q, shift, heights, {}, counts, original=original)
    return [(powers[317], r, powers[r], q) for _, powers in rows]


def one_height(A, B, p, start, floor, counts):
    # The other terminal here is a singleton q > floor.
    if A >= B:
        return []
    j = p * (B - A) - B
    assert j
    eta = A + shift * (p - 1)
    if j < 0:
        limit = (A - 1) // -j
    else:
        K = (p * A - 1) // j
        K -= (K - 1) % 6
        if K <= floor:
            return []
        limit = (A * K + eta) // (p * A - j * K)
    out = []
    z, h = p**start, start
    while z <= limit:
        if admissible(p, h):
            counts["one-height quotient tests"] += 1
            den = j * z + A
            assert den > 0
            q, rem = divmod(p * A * z - eta, den)
            if not rem and q > floor and q % 6 == 1:
                assert A * block(p, h) * (q + 1) == B * z * q + shift
                out.append((p, h, q))
        z *= p
        h += 1
    return out


def small_repeated(A, B, r, floor, counts, e=4, h=2):
    floor = max(floor, r)
    if not admissible(r, h):
        h += 1
    assert admissible(317, e) and admissible(r, h)
    upper = F(A * 317 * r, B * 316 * (r - 1))
    out = []
    while True:
        counts["two-free-height boxes"] += 1
        ue, vr = 317**(e+1), r**(h+1)
        lower = upper * F(ue-1, ue) * F(vr-1, vr)
        delta = F(shift, B * 317**e * r**h)
        if lower >= 1:
            break
        qlo = max(floor+1, ((lower-delta)/(1-lower)).__ceil__())
        if upper < 1:
            qhi = (upper/(1-upper)).__ceil__()-1
            if qlo > qhi:
                break
            if qhi-qlo <= 12:
                for q in range(qlo, qhi+1):
                    if q % 6 == 1:
                        out.extend(fixed(A, B, r, q, counts))
                break
        # Separate a whole height slice, then continue with the higher box.
        if ue <= vr:
            for _, found_h, q in one_height(A*block(317,e), B*317**e, r, h, floor, counts):
                out.append((e, r, found_h, q))
            e += 2
            while not admissible(317,e):
                e += 2
        else:
            for _, found_e, q in one_height(A*block(r,h), B*r**h, 317, e, floor, counts):
                out.append((found_e, r, h, q))
            h += 1
            while not admissible(r,h):
                h += 1
    return out


def small_singleton(A, B, q, counts):
    # q is fixed, the larger repeated r is not; no primality screen is needed.
    A, B = A*(q+1), B*q
    j = 316*B - 317*A
    assert j != 0
    if j < 0:
        stop = (A-1)//-j + 1
        eventual = None
    else:
        C = 316*B
        eventual = (C-1)//j
        stop = -(-(eventual*A)//(C-eventual*j))
    out=[]
    e,z=4,317**4
    while z < stop:
        if admissible(317,e):
            den=j*z+A
            assert den>0
            r=316*B*z//den
            if r>q:
                counts["pre-stability powers"]+=1
                az,bz=A*block(317,e),B*z
                d=bz-az
                rem=bz-d*r
                if rem>0:
                    sub,left=divmod(d+shift,rem)
                    if not left:
                        v=1+(r-1)*sub
                        h=0
                        while v%r==0:
                            h+=1
                            v//=r
                        if v==1 and h>=2:
                            assert az*block(r,h)==bz*r**h+shift
                            out.append((e,r,h,q))
        e+=1
        z*=317
    if eventual and eventual>q:
        counts["eventual repeated bases"]+=1
        rows = recover(A,B,shift,{317:4,eventual:2},{},counts)
        out.extend((powers[317], eventual, powers[eventual], q) for _, powers in rows)
    return out


def run(stream):
    counts=Counter()
    hits=[]
    for row in stream:
        kind, *args = row.split()
        *s, r, q = map(int,args)
        assert len(s)==6
        A,B=104*prod(p+1 for p in s),105*prod(s)
        counts[kind]+=1
        if kind == "R":
            matches=small_repeated(A,B,r,s[-1],counts)
        elif kind == "P":
            matches=fixed(A,B,r,q,counts)
        else:
            assert kind == "S"
            matches=small_singleton(A,B,q,counts)
        if matches:
            hits.append((row.strip(),matches))
            print("POSSIBLE ARITHMETIC ROW",hits[-1],flush=True)
    print("frontier and full-height counts",dict(counts),"arithmetic rows",len(hits),flush=True)
    return hits


def controls():
    for e, r, h, q in [(4, 1013, 2, 1033), (6, 1103, 4, 1117),
                        (10, 1013, 2, 967), (6, 1171, 3, 967),
                        (4, 1013, 2, 1000003), (6, 1103, 4, 1000000000177),
                        (4, 3000017, 2, 967), (6, 1013, 2, 2000000011)]:
        assert admissible(317,e) and admissible(r,h) and q % 6 == 1
        n = 317**e * r**h * q
        s = block(317,e) * block(r,h) * (q+1)
        assert gcd(s,n)==1 and gcd(s,105*157)==1
        A = shift*pow(s,-1,n)%n+n
        B = (A*s-shift)//n
        assert A*s==B*n+shift
        counts = Counter()
        if r<q:
            answer = small_repeated(A,B,r,942,counts)
        else:
            answer = small_singleton(A,B,q,counts)
        assert (e,r,h,q) in answer
        paired = fixed(A,B,r,q,counts)
        assert (e,r,h,q) in paired
        print("planted", (e,r,h,q), "recovered",answer,"counts",dict(counts))


if __name__ == "__main__":
    if argv[1:] == ["controls"]:
        controls()
    else:
        run(stdin)
