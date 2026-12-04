"""Independent binary recurrent carry test using edge-resolved first moments."""
from collections import deque, defaultdict
from functools import lru_cache
import sys
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
import sympy as sp

def inventory(a):
    digits=(0,1,a,a+1)
    @lru_cache(None)
    def from_carry(c,r):
        return sum(1<<((c+x-r)//3) for x in digits if (c+x-r)%3==0)
    def successor(mask,r):
        u=0
        while mask:
            low=mask & -mask
            u |= from_carry(low.bit_length()-1,r)
            mask-=low
        return u
    rows={};queue=deque([1]);seen={1}
    while queue:
        m=queue.popleft(); row=[successor(m,r) for r in range(3)];rows[m]=row
        for s in row:
            if s not in seen:queue.append(s);seen.add(s)
    rev=defaultdict(list)
    for m,row in rows.items():
        for s in row:rev[s].append(m)
    # One reverse traversal from all immediately rejecting carry masks.
    unsafe={m for m in rows if not m & 1};todo=list(unsafe)
    while todo:
        for u in rev[todo.pop()]:
            if u not in unsafe:unsafe.add(u);todo.append(u)
    todo=[unsafe];sccs=[]
    while todo:
        region=todo.pop()
        order=sorted(region);ix={m:i for i,m in enumerate(order)}
        edges=[(ix[m],ix[t]) for m in order for t in rows[m] if t in region]
        u,v=zip(*edges) if edges else ([],[])
        graph=csr_matrix(([1]*len(edges),(u,v)),shape=(len(order),len(order)))
        cnt,labels=connected_components(graph,directed=True,connection='strong')
        groups=[set() for _ in range(cnt)]
        for m,label in zip(order,labels):groups[label].add(m)
        for group in groups:
            keep={m for m in group if sum(t in group for t in rows[m])>=2}
            if keep and keep!=group:todo.append(keep)
            elif keep:sccs.append(group)
    return rows,sccs

def edge_candidates(rows,g):
    ss=sorted(g);ind={s:i for i,s in enumerate(ss)}
    arcs={s:[(r,t) for r,t in enumerate(rows[s]) if t in g] for s in ss}
    if any(len(a)>2 for a in arcs.values()):return 'nonbinary'
    n=len(g);mat=sp.MutableSparseMatrix(n,n,{(i,i):2 for i in range(n)});rhs=sp.zeros(n,1)
    for s in ss:
        i=ind[s]
        for d,t in arcs[s]:
            rhs[i]+=d;mat[i,ind[t]]-=3
    mu=sp.polys.matrices.DomainMatrix.from_Matrix(mat)
    b=sp.polys.matrices.DomainMatrix.from_Matrix(rhs)
    num,den=mu.solve_den(b)
    x=num.to_Matrix()/sp.Integer(den)
    candidates={abs(2*(x[ind[s]]-3*x[ind[t]]-d)) for s in ss for d,t in arcs[s]}
    return str(next(iter(candidates))) if len(candidates)==1 else 'inconsistent'

if __name__=='__main__':
    amax=int(sys.argv[1]) if len(sys.argv)>1 else 67
    for a in range(5,amax+1,2):
        if a%3==0:continue
        rows,groups=inventory(a)
        ans=sorted((len(g),edge_candidates(rows,g)) for g in groups)
        print(a,len(rows),ans,flush=True)
