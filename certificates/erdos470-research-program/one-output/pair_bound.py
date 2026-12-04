"""Bound compatible normal repunit lengths using disjoint forbidden pairs."""
import json
from math import isqrt
from pathlib import Path


def prime(x):
    return x>=2 and all(x%h for h in range(2,isqrt(x)+1))


def neighbors(ell):
    e=ell-1
    for d in (2,3):
        yield d*e+1
        if e%d==0:
            yield e//d+1


def length_bounds(target=712):
    # A matching suffices. The search augments it as each new possible length arrives.
    selected=[3]
    used=set()
    partner={}
    last={}
    def augment(v,seen):
        for q in neighbors(v):
            if q in seen or q not in used:continue
            seen.add(q)
            if q not in partner or augment(partner[q],seen):
                partner[q],partner[v]=v,q
                return True
        return False
    for p in range(53,10000,2):
        if not prime(p):continue
        used.add(p)
        augment(p,set())
        assert all(partner[t]==q and t in neighbors(q) for q,t in partner.items())
        upper=1+len(used)-len(partner)//2
        if upper>len(selected):
            assert upper==len(selected)+1
            selected.append(p)
        if upper==target:
            last={'length':p,'eligible_above_50':len(used),'pairs':sorted((q,t) for q,t in partner.items() if q<t)}
            break
    assert len(selected)==target
    return selected,last


if __name__=='__main__':
    lengths,final=length_bounds()
    rows=[]
    for r in range(713):
        k=max(0,7115-10*r)
        d=lengths[r-1] if r else 1
        rows.append((max(k*k,5*(d-1)*(r+3*k)),r,k,d))
    print('minimum decimal orders, R, K, length',min(rows))
    print('second smallest',sorted(rows)[1])
    print('at final length',final['length'],'vertices',final['eligible_above_50'],'disjoint pairs',len(final['pairs']))
    Path(__file__).with_name('matching.json').write_text(json.dumps({'minimum':min(rows),'second':sorted(rows)[1],**final},indent=2)+'\n')
