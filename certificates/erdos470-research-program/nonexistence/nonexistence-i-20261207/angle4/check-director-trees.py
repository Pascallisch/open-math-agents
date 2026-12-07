import json
from collections import Counter
from pathlib import Path
from math import prod
from reproduce import proven_prime, sigma_block

here=Path(__file__).resolve().parent
director=here.parents[2]/'actual-excess-directive'/'angular'/'order'/'census.json'
data=json.loads(director.read_text())
def val(n,p):
    v=0
    while n%p==0:
        v+=1;n//=p
    return v
def named(node):
    return node[1] if isinstance(node[0],str) else node[0]
witnesses=set()
leaf_types=Counter()
max_edges=0
for idx,cert in data['parameters'].items():
    t=int(idx); S=120*t*t-64*t+13; A=(S+1)//2
    u=3*S+8; P=(u-30*t,u,u+30*t-16)
    e=2*S-268; top=e+2*A*prod(P)
    limit=(top-1)//e
    assert all(proven_prime(p) for p in P)
    lengths=[2*k+1 for k in range(1,limit.bit_length()) if sigma_block(3,2*k)<=limit]
    def order_blocked(q):
        return all(q>n and all((q-1)%d for d in range(3,n+1,2) if n%d==0)
                   for n in lengths)
    # More generally ramification requires q|n, rather than q<=n, but the
    # looser condition in this certificate already suffices on all its leaves.
    if 'q' in cert:
        q=cert['q']; assert proven_prime(q)
        assert S%q==0 or val(A,q)%2==1
        assert order_blocked(q)
        continue
    root=cert['tree'];p0=named(root)
    assert A%p0==0
    pending=[(root,val(A,p0),0)]
    while pending:
        node,minimum,edges=pending.pop(); p=named(node); assert proven_prime(p)
        witnesses.add(p)
        if node[0]=='outside':
            assert p in P and minimum>0;leaf_types['fresh']=leaf_types['fresh']+1
            max_edges=max(max_edges,edges)
            continue
        if node[0]=='order':
            floor=minimum+minimum%2
            assert val(S,p)+floor>val(A,p) and order_blocked(p)
            max_edges=max(max_edges,edges);leaf_types['order']+=1
            continue
        _,claimed,children=node
        assert claimed==minimum
        expected={v for v in range(minimum+minimum%2,limit.bit_length()+1,2)
                  if sigma_block(p,v)<=limit}
        assert set(v for v,_,_ in children)==expected and len(children)==len(expected)
        if not children:
            leaf_types['height']+=1;max_edges=max(max_edges,edges)
        for v,F,child in children:
            assert sigma_block(p,v)==F
            q=named(child)
            forced=val(F,q)-val(S,q)
            assert forced>0
            pending.append((child,val(A,q)+forced,edges+1))
print('Director trees replayed:',len(data['parameters']),'terminal types',dict(leaf_types))
print('Maximum forced-output edges in one branch:',max_edges,'distinct witness primes:',len(witnesses))
