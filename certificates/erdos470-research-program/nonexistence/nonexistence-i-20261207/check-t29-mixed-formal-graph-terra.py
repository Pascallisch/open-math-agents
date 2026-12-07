"""Small structural checks for the all-n formal supply gadget; no census."""
from collections import Counter, deque
from math import isqrt

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

assert prime(41) and prime(71) and prime(1723)
assert 41**2+41+1==1723
z=1445413861
assert prime(6101) and prime(z)
assert sum(1723**j for j in range(5))==6101*z
assert 1723%15==13 and 6101%15==11 and z%15==1

def check(n):
    nodes=[(i,'s',j) for i in range(n) for j in range(1,13)]
    nodes += [(i,'q',q) for i in range(n) for q in 'ABCD']
    residues={v:(11 if v[1]=='s' else {'A':7,'B':4,'C':13,'D':13}[v[2]]) for v in nodes}
    edges=[]
    for i in range(n):
        for j in range(1,5):
            edges.extend([((i,'s',j),(i,'q','A')),((i,'s',j),(i,'q','B'))])
        for j in range(5,9):edges.append(((i,'s',j),(i,'q','C')))
        for j in range(9,13):edges.append(((i,'s',j),(i,'q','D')))
        for j in range(1,5):
            edges.extend([((i,'q','A'),(i,'s',j)),((i,'q','C'),(i,'s',j))])
        edges.extend([((i,'q','A'),(i,'s',5)),((i,'q','D'),(i,'s',5))])
        for j in range(6,10):
            edges.extend([((i,'q','B'),(i,'s',j)),((i,'q','D'),(i,'s',j))])
        edges.extend([((i,'q','B'),(i,'s',10)),((i,'q','C'),(i,'s',10))])
        for j in (11,12):
            edges.extend([((i,'q','C'),(i,'s',j)),((i,'q','D'),(i,'s',j))])
    for i in range(n):
        edges.remove(((i,'s',1),(i,'q','B')))
        edges.append(((i,'s',1),((i+1)%n,'q','B')))
    root=(0,'s',5); edges.remove(((0,'q','A'),root))
    external={ (0,'q','A'):[11] }  # formal output prime 71, residue 11 mod 15
    indeg=Counter(v for _,v in edges); out=Counter(u for u,_ in edges)
    for v in nodes:
        height=2 if v[1]=='s' else 4
        assert indeg[v]==height-(v==root)
        dest=[residues[w] for u,w in edges if u==v]+external.get(v,[])
        assert prodmod(dest)==sum(pow(residues[v],j,15) for j in range(height+1))%15
    seen={root};queue=deque([root])
    while queue:
        u=queue.popleft()
        for a,b in edges:
            if a==u and b not in seen:seen.add(b);queue.append(b)
    assert len(seen)==len(nodes)
    assert out[(0,'s',5)]==1 and ((0,'s',5),(0,'q','C')) in edges
    return len(nodes),len(edges)

def prodmod(xs):
    p=1
    for x in xs:p=p*x%15
    return p

for n in (1,2,3):print('PASS',n,check(n))
