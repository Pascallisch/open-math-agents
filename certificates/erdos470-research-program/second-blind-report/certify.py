import json
from itertools import product
from math import prod
from classify import candidates,supports,entry

def witnesses(base,aa,n,e):
    divs=sorted(prod(t) for t in product(*([p**i for i in range(a+1)] for p,a in zip(base,aa))) if prod(t)<n and prod(t)<=e)
    small=[d for d in divs if d<=400]
    cap=min(e,sum(small))
    reach=[1]
    mask=(1<<(cap+1))-1
    for d in small: reach.append((reach[-1]|(reach[-1]<<d)) & mask)
    def recover(x):
        if x>cap or not ((reach[-1]>>x)&1): return None
        out=[]
        for d,bits in zip(reversed(small),reversed(reach[:-1])):
            if not (bits>>x)&1:
                out.append(d); x-=d
        assert x==0
        return out
    ds=[d for d in reversed(divs) if d>400]
    tail=[0]*(len(ds)+1)
    for i in reversed(range(len(ds))): tail[i]=tail[i+1]+ds[i]
    def assemble(i,x):
        w=recover(x)
        if w is not None: return w
        if i==len(ds) or x>tail[i]+cap: return None
        if ds[i]<=x:
            w=assemble(i+1,x-ds[i])
            if w is not None: return [ds[i]]+w
        return assemble(i+1,x)
    return assemble(0,e)

def run():
    records=[]
    for base in supports():
        for aa in candidates(base):
            n,e=entry(base,aa)
            w=witnesses(base,aa,n,e)
            if w is None:
                raise ValueError(('No complement',base,aa,n,e))
            assert len(w)==len(set(w)) and sum(w)==e
            assert all(n%d==0 and 0<d<n for d in w)
            records.append(dict(primes=base,exponents=aa,number=n,excess=e,omitted=w))
    with open('certificates.json','w') as dest:
        json.dump(records,dest,indent=1)
        dest.write('\n')
    print('certified',len(records),'longest witness',max(len(r['omitted']) for r in records))
if __name__=='__main__':
    run()
