"""Exact natural-number tests of the analytic near-cap spacing and fringe iff."""
from math import isqrt
from pathlib import Path
import runpy
carry=runpy.run_path(str(Path(__file__).parents[1]/'hundredseventyfirst/layer-automaton.py'))['solve']

def isprime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

def missing(bits,S):
    m=((1<<(S+1))-1)^bits
    out=[]
    while m:
        bit=m&-m
        out.append(bit.bit_length()-1)
        m^=bit
    return out

def exact_bitset(coins):
    bits=1
    for d in coins:bits|=bits<<d
    return bits

P=sorted(q for q in range(2,786976) if q>=564542 and isprime(q))
assert P[0]>=564542 and len(P)>10000 and P[-1]==786971
Z={2,14,17,70,73,85,88,91}
over=[q for q in P if q>786792]
kept=[q for q in over if 786975-q>=max(Z) and 786975-q not in {a+b for a in Z for b in Z}]
assert kept==[786803,786823,786833,786859,786881]
print("H=906465 exact prime band count / over-cap primes / unchanged over-cap fringes:",len(P),len(over),kept,flush=True)

done=levels=changed=unchanged=0
for H in range(3,651):
    ds=[a for a in range(1,H+1) if H%a==0]
    s=sum(ds[:-1])
    if s>=H or s<12:continue
    bad=missing(exact_bitset(ds[:-1]),s)
    for d in (2,3,4):
        if any(y-x<=d for x,y in zip(bad,bad[1:])):continue
        if bad and bad[0]<d:continue
        Z={x for x in bad if x*2<=s}
        F=max(max(Z,default=-1)+1,d)
        if not 2*F<=s:continue
        qs=[q for q in range((H+s+2*F+2)//3,min(s,H-2*F)+1) if H%q and isprime(q)]
        for index,q in enumerate(qs):
            S=H+s+q*s
            target={*Z,*(S-z for z in Z)}
            dlt=s-q
            same=dlt>=max(Z,default=0) and dlt not in {x+y for x in Z for y in Z}
            bits=exact_bitset(ds+[(q*a) for a in ds[:-1]])
            out=missing(bits,S)
            assert all(y-x>d for x,y in zip(out,out[1:]))
            assert (set(out)==target)==same
            bad_base={z for z in Z if z>dlt or dlt-z in Z}
            if bad_base:
                pred=q*max(Z)+2*q+max(bad_base)
                assert max(x for x in out if 2*x<S)==pred
                if index==len(qs)-1 and H<=400:
                    S2=H+s+q*S
                    if S2<2_000_000:
                        direct2=exact_bitset(ds+[q*a for a in ds]+[q*q*a for a in ds[:-1]])
                        mask=(1<<((S2+1)//2))-1
                        pred2=q*pred+2*q+max(bad_base)
                        assert ((~direct2)&mask).bit_length()-1==pred2

            done+=1;unchanged+=same;changed+=not same
            if index==0 or index==len(qs)-1:
                # Degree of carry graph varies with core. Replay selected first
                # and last bases for all distances, with no exponent cap.
                assert all(carry(H,q,r)[2] is None for r in range(1,d+1))
                levels+=1
assert changed and unchanged and levels>0
print('actual exact finite P_1 checks:',done,'changed',changed,'unchanged',unchanged)
print('core/prime/spacing triples with independent arbitrary-height graph checks:',levels)
