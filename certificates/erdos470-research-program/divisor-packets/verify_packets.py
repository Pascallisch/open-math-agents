"""Independent direct-divisor audit of the two packet applications."""
from array import array
from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path
import json


def divisors(n):
    v = {a for a in range(1,isqrt(n)+1) if n%a==0}
    return sorted(v|{n//a for a in v})


def reach(terms,ceil):
    value = 1
    mask = (1<<(ceil+1))-1
    for x in terms:
        if x<=ceil:
            value |= (value<<x)&mask
    return value


def primes_in(ds):
    return [p for p in ds if p>1 and all(p%a for a in range(2,isqrt(p)+1))]


def abundant_inputs(cap, odd_only):
    # Mark every multiple of each nondeficient integer as imprimitive.
    total = array('I',[0])*(cap+1)
    step = 2 if odd_only else 1
    for d in range(1,cap+1,step):
        for n in range(d,cap+1,step*d):
            total[n] += d
    excluded = bytearray(cap+1)
    for n in range(1,cap+1,step):
        if total[n]<2*n:
            continue
        if not excluded[n] and total[n]>2*n:
            yield n,total[n]-2*n
        start = n*(1+step)
        if not excluded[n] and start<=cap:
            excluded[start:cap+1:step*n] = b'\x01'*((cap-start)//(step*n)+1)


def audit_odd():
    cards = [json.loads(l) for l in Path('direct-cards.jsonl').read_text().splitlines()]
    by_pair = {(c['n'],c['q']):c for c in cards}
    assert len(by_pair)==len(cards)
    count=Counter()
    seen=set()
    for n,E in abundant_inputs(1000000,True):
        count['primitive']+=1
        ds=divisors(n)
        for q in primes_in(ds):
            count['pairs']+=1
            P=n//q
            core=[d for d in ds if d%q]
            tops=[d for d in divisors(P) if d<P]
            m,t=reach(core,E),reach(tops,E//q)
            raw=m>>E&1
            one=any((E-x)%q==0 and t>>((E-x)//q)&1 for x in [0]+[d for d in core if d<=E])
            count['raw']+=raw
            count['zero_or_singleton']+=one
            count['fail_both_for_this_coordinate']+=not(raw or one)
            if (n,q) not in by_pair:
                continue
            c=by_pair[n,q];seen.add((n,q))
            assert not raw and not one and c['E']==E
            rho=c['rho']; flat = [i for b in c['packets'] for i in b]
            assert len(flat)==len(set(flat)) and all(d in core for d in flat)
            assert rho not in flat and (not rho or rho in core)
            assert all(sum(block)%q==0 for block in c['packets'])
            weights=[sum(b)//q for b in c['packets']]
            a={0}
            for x in weights:
                a.update([v+x for v in a])
            b=sorted(a)
            assert b[-1]==c['H'] and max(y-x for x,y in zip(b,b[1:]))==c['G']
            L,U=c['interval']
            assert U-L+1>=c['G'] and all(t>>j&1 for j in range(L,U+1))
            assert (E-rho)%q==0 and L<=(E-rho)//q<=U+c['H']
            w=c['represented_excess']
            assert len(w)==len(set(w)) and sum(w)==E and all(d<n and n%d==0 for d in w)
    assert seen==set(by_pair)
    print('Odd direct scan',dict(count),'valid certificate coordinates',len(seen),'inputs',len({n for n,q in seen}))


def audit_multiples():
    weird=[]
    count=Counter()
    for n,E in abundant_inputs(100000,False):
        count[n%2]+=1
        ds=divisors(n)
        if not (reach(ds[:-1],E)>>E&1):
            weird.append(n)
    failures=[]
    total=0
    for n in weird:
        for q in primes_in(divisors(n)):
            m=q*n;v=divisors(m);E=sum(v)-2*m;assert E>0
            if not (reach(v[:-1],E)>>E&1):failures.append((n,q))
            total+=1
    assert failures==[(7192,31),(83312,127)]
    print('Strict primitive inputs through 100000 by parity',dict(count),'weird',len(weird),'prime coordinates',total,'semiperfect successors',total-len(failures),'weird successors',failures)


if __name__=='__main__':
    audit_multiples()
    audit_odd()
