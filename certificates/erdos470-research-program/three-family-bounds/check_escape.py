"""Independent finite certificate for three families of ternary divisor sums."""
import argparse
from collections import deque
from fractions import Fraction
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from sympy import Matrix, eye

def carries(a):
    highest=(a+1)//2
    digits=(0,1,a,a+1)
    # Apply the transition five mask bits at a time.
    tables=[]
    for offset in range(0,highest+1,5):
        block=[]
        for word in range(32):
            cols=[0,0,0]
            for i in range(5):
                if word>>i&1:
                    for d in digits:
                        c,r=divmod(offset+i+d,3)
                        cols[r]|=1<<c
            block.append(cols)
        tables.append(block)
    states=[1];indices={1:0};edges=[];incoming=[[]]
    for state,mask in enumerate(states):
        target=[0,0,0]
        for block in tables:
            if not mask:break
            m=block[mask&31]
            for digit in range(3):target[digit]|=m[digit]
            mask>>=5
        row=[]
        for m in target:
            if m not in indices:
                indices[m]=len(states);states.append(m);incoming.append([])
            dest=indices[m];row.append(dest);incoming[dest].append(state)
        edges.append(row)
    unsafe={i for i,s in enumerate(states) if s%2==0}
    stack=list(unsafe)
    while stack:
        for i in incoming[stack.pop()]:
            if i not in unsafe:unsafe.add(i);stack.append(i)
    return edges,unsafe

def solve_kernel(edges,group):
    vertices=sorted(group)
    index={s:i for i,s in enumerate(vertices)}
    transitions=[[(d,index[v]) for d,v in enumerate(edges[s]) if v in group] for s in vertices]
    assert all(len(row)==2 for row in transitions),'three internal digits need another argument'
    n=len(vertices);A=2*eye(n);rhs=[]
    for i,row in enumerate(transitions):
        rhs.append(sum(d for d,_ in row))
        for _,k in row:A[i,k]-=3
    rhs=Matrix(rhs)
    mean=A.inv(method='DM')*rhs
    assert A*mean==rhs
    gaps=[]
    for row in transitions:
        d,v=row[0];e,w=row[1]
        gap=Fraction(e-d+3*(mean[w]-mean[v]))
        assert gap.denominator%3
        gaps.append(gap)
    return gaps

def components(edges,vertices):
    verts=sorted(vertices);idx={s:i for i,s in enumerate(verts)}
    dest=[];offset=[0]
    for s in verts:
        dest.extend(idx[t] for t in edges[s] if t in vertices)
        offset.append(len(dest))
    adjacency=csr_matrix(([1]*len(dest),dest,offset),shape=(len(verts),len(verts)))
    n,labels=connected_components(adjacency,directed=True,connection='strong')
    parts=[set() for _ in range(n)]
    for s,l in zip(verts,labels):parts[l].add(s)
    return parts

def order3(n):
    assert n
    out=0
    while n%3==0:n//=3;out+=1
    return out

def audit(a,b):
    edges,unsafe=carries(a)
    kernels=[];unresolved=[]
    def escape(V):
        if not V:return 0
        if len(V)==1:
            v=next(iter(V))
            if edges[v].count(v)<2:return 1
        parts=components(edges,V)
        if len(parts)>1:
            groupof={s:i for i,g in enumerate(parts) for s in g}
            deps=[set() for _ in parts];pred=[set() for _ in parts]
            for s in V:
                g=groupof[s]
                for target in edges[s]:
                    if target in V:
                        h=groupof[target]
                        if g!=h:deps[g].add(h);pred[h].add(g)
            # A path may traverse several components, never revisiting one.
            limit=[escape(g) for g in parts];remaining=list(map(len,deps));suffix=[0]*len(parts)
            queue=deque(i for i,k in enumerate(remaining) if k==0)
            processed=0
            while queue:
                i=queue.popleft();processed+=1
                for h in pred[i]:
                    suffix[h]=max(suffix[h],limit[i]+suffix[i]);remaining[h]-=1
                    if not remaining[h]:queue.append(h)
            assert processed==len(parts)
            return max(x+y for x,y in zip(limit,suffix))
        sub={s for s in V if sum(w in V for w in edges[s])>=2}
        if len(sub)<len(V):return 1+escape(sub)
        if any(sum(w in V for w in edges[s])>2 for s in V):
            unresolved.append(len(V));return 0
        gaps=solve_kernel(edges,V)
        # If every state admits a fully trapped tree at every precision, its
        # conditional low-digit means must differ by +b or -b. A single
        # incompatible state suffices, since every internal word is visited.
        vals=sorted(set(map(abs,gaps)))
        kernels.append((len(V),tuple(str(x) for x in vals)))
        if len(vals)==1 and vals[0].denominator==1 and vals[0].numerator%2:
            unresolved.append(len(V));return 0
        # Bound at a specific odd b. Walk to an incompatible vertex along a
        # shortest internal path if the tree has not already left the group.
        good={s for s,g in zip(sorted(V),gaps) if abs(g)!=b}
        assert good
        costs={}
        for s,g in zip(sorted(V),gaps):
            if s in good:
                costs[s]=1+max(order3(g.numerator+g.denominator*b),order3(g.numerator-g.denominator*b))
        dist=dict(costs)
        while len(dist)<len(V) or any(dist[s]>1+min((dist[v] for v in edges[s] if v in dist),default=float('inf')) for s in dist):
            old=dict(dist)
            for s in V:
                available=[old[v] for v in edges[s] if v in old]
                if available:dist[s]=min(dist.get(s,float('inf')),1+min(available))
            assert old!=dist
        return max(dist.values())
    height=escape(unsafe)
    print('a',a,'masks',len(edges),'unsafe',len(unsafe),'components',sorted(kernels),'unresolved',unresolved,'b',b,'escape height',height if not unresolved else None,flush=True)
    return height if not unresolved else None

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('coefficients',type=int,nargs='+');p.add_argument('--b',type=int,default=101)
    q=p.parse_args()
    for a in q.coefficients:
        assert a>1 and a%2 and a%3 and q.b>1 and q.b%2 and q.b%3 and a!=q.b
        audit(a,q.b)
