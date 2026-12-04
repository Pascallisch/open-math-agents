"""Independent signed primitive-slope census using input, not output, branching.

The optional d cutoff only affects which scaling certificates are discovered.
Any unresolved branch is printed as such. The regime takes all positive excess.
"""
import argparse
import json
import re
from collections import Counter
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
from mordell_primitive_filters import factor, geom, all_divisors_with_cap


def v2(n):
    return (n & -n).bit_length()-1


@lru_cache(50000)
def omit(b,j,d):
    target=j*d
    if target>=b*d or target>4000000:
        return False
    divs=all_divisors_with_cap(factor(b*d),target)
    if sum(divs)<target:
        return False
    # Greedy or exact 0/1 bitset on all available divisors at/below the target.
    rem=target
    for x in sorted(divs,reverse=True):
        if x<=rem:
            rem-=x
    if rem==0:
        return True
    cap=(1<<(target+1))-1
    mask=1
    for x in sorted(divs):
        mask|=(mask<<x)&cap
        if mask>>target:
            return True
    return False


def solve(b,j,dmax,nodelimit):
    tally=Counter()
    openstates=[]
    def visit(exact):
        if openstates:
            return
        if sum(tally.values())>=nodelimit:
            openstates.append(['limit',list(exact.items())])
            return
        tally['nodes']+=1
        u=2*b+j
        output=prod(geom(p,e) for p,e in exact.items())
        if v2(output)>v2(u):
            tally['2-adic']+=1
            return
        quot=output//gcd(u,output)
        req=factor(b*quot).copy()
        for p,e in exact.items():
            if req.get(p,0)>e:
                tally['upper exponent']+=1
                return
            req[p]=e
        # Exact binary component of sigma is v2(u), as N/b is odd.
        if v2(output)==v2(u):
            for p,e in list(req.items()):
                if p not in exact and e%2:
                    req[p]+=1
        L=prod(p**e for p,e in req.items())
        assert L%b==0
        for p,e in req.items():
            if j*(geom(p,e)-1)>=2*b:
                tally['deletion']+=1
                return
        for d in sorted(all_divisors_with_cap(factor(L//b),dmax)):
            if omit(b,j,d):
                tally['scaled target']+=1
                tally['max d']=max(tally['max d'],d)
                return
        SL=prod(geom(p,e) for p,e in req.items())
        if SL>=2*L:
            if SL*b!=u*L:
                tally['forced nondeficient divisor']+=1
                return
            if omit(b,j,L//b):
                tally['exact primitive representative']+=1
                return
            openstates.append(['exact point',L,SL])
            return
        rem=[]
        for p,lo in req.items():
            if p in exact:
                continue
            opts=[]
            e=lo
            while j*(geom(p,e)-1)<2*b:
                if v2(output)+v2(geom(p,e))<=v2(u):
                    opts.append(e)
                e+=1
            rem.append((len(opts),-p,opts))
        if not rem:
            openstates.append(['all compulsory fixed',sorted(exact.items()),L])
            return
        _,negp,choices=min(rem)
        p=-negp
        for e in choices:
            visit(dict(exact)|{p:e})
    if b%2==0:
        return {'even denominator':1},[]
    if j>=b:
        return {'relative excess':1},[]
    visit({})
    return dict(tally),openstates


def point_slopes(low,high):
    slopes={}
    for token,sgn in [('p',1),('n',-1)]:
        data=Path('/tmp/e470-scout-mordell-'+token+'1.txt').read_bytes()
        it=(int(m.group()) for m in re.finditer(rb'-?\d+',data))
        for v in it:
            if sgn*v>high:
                break
            cnt=next(it)
            for _ in range(cnt):
                x,y=next(it),next(it)
                assert y*y-x*x*x==v
                if sgn*v<=low or x<=0 or y<=0:
                    continue
                C=x**3 if sgn>0 else y*y
                g=gcd(C,2*v)
                slopes.setdefault((C//g,2*abs(v)//g),[]).append((v,x,y))
    return slopes


def main():
    p=argparse.ArgumentParser()
    p.add_argument('low',type=int);p.add_argument('high',type=int);p.add_argument('out',type=Path)
    p.add_argument('--d',type=int,default=2000);p.add_argument('--nodes',type=int,default=150000)
    a=p.parse_args()
    slopes=point_slopes(a.low,a.high)
    closure=Counter()
    opens=[];records=[]
    for b,j in sorted(slopes,key=lambda s:s[0]/s[1]):
        counts,states=solve(b,j,a.d,a.nodes)
        if states:
            opens.append((b,j,states))
        records.append([b,j,slopes[b,j],counts,states])
        closure['slopes']+=1;closure['open']+=bool(states)
        closure['positive coordinate rows']+=len(slopes[b,j])
        closure['nodes']+=counts.get('nodes',0)
        closure['max scaling divisor']=max(closure['max scaling divisor'],counts.get('max d',0))
        if states or counts.get('nodes',0)>200:
            print('SLOPE',b,j,counts,states,flush=True)
    print('TOTAL',dict(closure),'residual',[(b,j) for b,j,s in opens],flush=True)
    a.out.write_text(json.dumps({'absolute_k':[a.low+1,a.high],'counts':dict(closure),'slopes':records},separators=(',',':'))+'\n')


if __name__=='__main__':
    main()
