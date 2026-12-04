"""Finite adversarial tests of disjoint tensor choices and repeated-factor exchanges."""
from itertools import combinations,product
from math import prod
from sympy import isprime
pairs=[(103,101),(109,107),(139,137),(151,149),(181,179),(193,191),(199,197)]
ps=[p for pair in pairs for p in pair]
assert all(isprime(p) and 101<=p<=202 for p in ps)
ex={p:1+i%5 for i,p in enumerate(ps)}
H=prod(p**e for p,e in ex.items())
glob=set()
for k in range(1,len(pairs)+1):
    for js in combinations(range(len(pairs)),k):
        subsets=[[],[]]
        for choices in product(range(2),repeat=k):
            z=prod(pairs[j][v] for j,v in zip(js,choices))
            assert z not in glob and H%z==0 and z<H
            glob.add(z);subsets[sum(choices)%2].append(z)
        assert sum(subsets[0])-sum(subsets[1])==2**k
print('seven genuine disjoint signed blocks, actual tensor coins',len(glob))

for t in [2,3,4]:
    # Includes pure near-top and pure near-bottom capacities in a single repeated block.
    examples=[]
    hi=max(ex,key=ex.get)
    fs=dict.fromkeys(ps,0);fs[hi]=t+1;examples.append(fs)
    fs=dict(ex);fs[hi]-=t-1;examples.append(fs)
    examples.append({p:e//2 for p,e in ex.items()})
    for fs in examples:
        D=prod(p**v for p,v in fs.items())
        down=[p for p in ps if fs[p]]
        up=[p for p in ps if fs[p]<ex[p]]
        if len(up)*2>=len(ps):
            removed=[p for p in ps for _ in range(fs[p])][:t+1]
            assert len(removed)==t+1
            choices=[p for p in up if p not in removed]
            result=[D//prod(removed)*prod(z) for z in combinations(choices,t)]
        else:
            added=[p for p in ps for _ in range(ex[p]-fs[p])][:t-1]
            assert len(added)==t-1
            choices=[p for p in down if p not in added]
            result=[D//prod(z)*prod(added) for z in combinations(choices,t)]
        assert result and len(result)==len(set(result))
        assert all(H%v==0 and v<D and (2**(t+1))*101*v>=D for v in result)
    j=t-1;floor=prod(sorted(ps)[:j])
    ds=[H//prod(v) for v in combinations(ps,j)]
    assert all(H%d==0 and d<=H//floor for d in ds)
    print('exchange and smallest-deletion endpoint, degree',t,'deletion coins',len(ds))
