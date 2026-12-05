"""Direct, recoverable proper-divisor certificates on all odd strict primitive abundant inputs."""
from array import array
from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path
import argparse
import json


def odd_sieve(limit):
    # Index i denotes 2*i+1.
    nslots = (limit+1)//2
    least = array('I', [0])*nslots
    for p in range(3, isqrt(limit)+1, 2):
        if least[p//2]:
            continue
        for i in range(p*p//2, nslots, p):
            if not least[i]:
                least[i] = p
    sig = array('Q', [0])*nslots
    sig[0] = 1
    for i in range(1, nslots):
        n = 2*i+1
        p = least[i]
        if not p:
            sig[i] = n+1
            continue
        k, power = n, 1
        while k%p == 0:
            power *= p
            k //= p
        sig[i] = sig[k//2]*((power*p-1)//(p-1))
    return least, sig


def factors(n, least):
    result = {}
    while n>1:
        p = least[n//2] or n
        n //= p
        result[p] = result.get(p,0)+1
    return result


def divisors(fact):
    ds = [1]
    for p,e in fact.items():
        ds = [x*p**i for x in ds for i in range(e+1)]
    return sorted(ds)


def bits(ds, cap):
    mask = (1<<(cap+1))-1
    b = 1
    for d in ds:
        if d<=cap:
            b = (b | b<<d)&mask
    return b


def recover(values, target):
    seen = {0:None}
    for i,v in enumerate(values):
        if target in seen:
            break
        for a in tuple(seen):
            b = a+v
            if b<=target and b not in seen:
                seen[b] = (a,i)
    out = []
    while target:
        target,i = seen[target]
        out.append(i)
    return out


def packets(ds, q):
    # Greedily use low-weight disjoint pairs and triples, then equal prefix residues.
    choices = sorted((sum(part)//q,part) for size in (2,3)
                     for part in combinations(ds,size) if sum(part)%q==0)
    pool = set(ds)
    blocks = []
    for h,part in choices:
        if all(d in pool for d in part):
            blocks.append((h,part))
            pool.difference_update(part)
    while pool:
        ordered = sorted(pool)
        indices = {0:0}
        rem = 0
        for i,x in enumerate(ordered,1):
            rem = (rem+x)%q
            if rem in indices:
                part = tuple(ordered[indices[rem]:i])
                blocks.append((sum(part)//q,part))
                pool.difference_update(part)
                break
            indices[rem] = i
        else:
            break
    return sorted(blocks)


def direct(n, q, exponent, ndiv, excess):
    P = n//q
    M = n//q**exponent
    base = [x for x in ndiv if M%x==0 and x<=excess]
    upper = [x for x in ndiv if x<P and P%x==0 and x<=excess//q]
    top = bits(upper,excess//q)
    reserves = [x for x in [0]+base if (excess-x)%q==0]
    unit = any((top>>((excess-x)//q))&1 for x in reserves)
    raw = (bits(base,excess)>>excess)&1
    if raw or unit:
        return bool(raw),unit,None
    for rho in reserves:
        t = (excess-rho)//q
        bs = packets([d for d in base if d!=rho and d<=q*t], q)
        total = gap = 0
        for h,_ in bs:
            gap = max(gap,h-total)
            total += h
        if not total:
            continue
        # Find a represented consecutive interval ending by t whose translates cover t.
        for end in range(max(0,t-total),t+1):
            start = end-gap+1
            if start<0 or ((top>>start)&((1<<gap)-1))!=(1<<gap)-1:
                continue
            vals = [h for h,_ in bs]
            hitmask = bits(vals,t-start)
            k = next(i for i in range(t-end,t-start+1) if hitmask>>i&1)
            selected = [bs[i] for i in recover(vals,k)]
            upper_terms = [upper[i]*q for i in recover(upper,t-k)]
            terms = sorted(([rho] if rho else [])+[x for _,block in selected for x in block]+upper_terms)
            assert sum(terms)==excess and len(set(terms))==len(terms)
            assert all(n%x==0 and x<n for x in terms) and upper_terms and k>0
            return False,False,dict(n=n,q=q,E=excess,rho=rho,G=gap,H=total,
                interval=[start,end],packets=[list(block) for _,block in bs],
                represented_excess=terms,upper_terms=upper_terms)
    return False,False,None


def run(limit, save):
    least,sigma = odd_sieve(limit)
    counts = Counter()
    rows = []
    for n in range(3,limit+1,2):
        E = sigma[n//2]-2*n
        if E<=0:
            continue
        f = factors(n,least)
        if any(sigma[(n//p)//2]>=2*(n//p) for p in f):
            continue
        counts['primitive'] += 1
        ds = divisors(f)
        assert sum(ds)==sigma[n//2] and ds[-1]==n
        for q,e in f.items():
            counts['pairs'] += 1
            raw,unit,cert = direct(n,q,e,ds,E)
            counts['raw'] += int(raw)
            counts['zero_or_singleton'] += int(unit)
            if not raw and not unit:
                counts['fail_both_for_this_coordinate'] += 1
            if cert:
                rows.append(cert)
    counts['new_coordinates'] = len(rows)
    counts['distinct_inputs_with_new_coordinates'] = len({row['n'] for row in rows})
    print(limit,json.dumps(dict(counts),sort_keys=True))
    if rows:
        print('first coordinate',json.dumps(rows[0]))
    if save:
        Path(save).write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in rows))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('limit',type=int)
    parser.add_argument('--save')
    args=parser.parse_args()
    run(args.limit,args.save)
