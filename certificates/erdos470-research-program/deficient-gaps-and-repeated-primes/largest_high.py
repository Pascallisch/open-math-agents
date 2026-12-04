"""Search all cubes and fourth powers in the largest exterior position."""
from collections import defaultdict
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path
import json
from sympy import isprime
H=3**7*7**3*13**4*19**3
S=293904846080000
R=3600000;P=250669916;CUT=50000000;start=1205287
assert 7_000_000_000**3>S*(R+1)*(P+1) and 18_000_000**2>S+2 and start**3>S+2
flags=run_path(str(Path(__file__).resolve().parents[1]/'three-prime-and-quartic'/'sum_search.py'))['sieve'](CUT)
M=2*S

def check(q,b,z,stats):
    if z<=0 or (z*pow(q,b,M)-q+1)%M: return
    v=(q**(b+1)-1)//(q-1)
    rp,rem=divmod(z*v-q,H)
    if rem or rp<=0:return
    total=2*(z*q**b-q+1)//S-rp-1
    stats['reconstructions']+=1
    delta=total*total-4*rp
    if total<=0 or delta<=0:return
    t=isqrt(delta)
    if t*t!=delta or (total-t)%2:return
    r,p=(total-t)//2,(total+t)//2
    if start<=r<p<q and isprime(r) and isprime(p) and isprime(q):
        assert S*(r+1)*(p+1)*v==2*H*r*p*q**b+2
        hit=[r,p,q,b];Path(__file__).with_name('ALERT-largest.json').write_text(json.dumps(hit))
        raise RuntimeError(hit)


def lookup(mod,b):
    rows=defaultdict(list)
    for q in range(mod):
        if gcd(q,mod)!=1:continue
        v=sum(pow(q,j,mod) for j in range(b+1))%mod
        if gcd(v,mod)==1:rows[q*pow(v,-1,mod)%mod].append(q)
    return rows


for b,top in [(4,18000000),(3,7000000000)]:
    stats={'primes_low':0,'output_residues_low':0,'small_z':0,'input_classes_high':0,'reconstructions':0}
    for q in range(start,min(CUT,top)+1):
        if not flags[q] or gcd(q,M)>1:continue
        stats['primes_low']+=1
        bound=(S*(min(q,R)+1)*(min(q,P)+1)//2+q-1)//q**b
        if bound<1:continue
        z=(q-1)*pow(q,-b,M)%M
        assert bound<M
        if 0<z<=bound:
            stats['output_residues_low']+=1
            check(q,b,z,stats)
    if top>CUT:
        # For q>CUT, p+1≤q. All z lie in the interval enumerated here.
        zmax=(S*(R+1)//2+1)//CUT**(b-1)
        mods=(2187,343,28561)
        tabs=[lookup(m,b) for m in mods]
        m,n,l=mods
        assert m*n*l>top
        mn=m*n
        i=pow(m,-1,n);j=pow(mn,-1,l)
        for z in range(1,zmax+1):
            stats['small_z']+=1
            a,beta,gamma=(t.get(z%m,()) for t,m in zip(tabs,mods))
            for a1 in a:
                for a2 in beta:
                    x=a1+m*((a2-a1)*i%n)
                    for a3 in gamma:
                        q=x+mn*((a3-x)*j%l)
                        if CUT<q<top:
                            stats['input_classes_high']+=1
                            check(q,b,z,stats)
    print(json.dumps(dict(exponent=b,counts=stats,hits=0)),flush=True)
