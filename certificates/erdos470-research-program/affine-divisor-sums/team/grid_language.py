"""Decide finiteness of integer subset-sum holes in the p-ray grid using digit carries."""
from collections import deque
from math import isqrt


def divisors(h):
    low=[d for d in range(1,isqrt(h)+1) if h%d==0]
    return sorted(set(low+[h//d for d in low]))


def grid_language(p,ds):
    digits=1
    for d in ds:
        digits|=digits<<d
    maxc=(sum(ds)-1)//(p-1)
    # Maps from individual old carries and a fixed target digit to a union of new carries.
    tables=[]
    for r in range(p):
        row=[]
        for c in range(maxc+1):
            row.append(sum(1<<k for k in range(maxc+1)
                           if 0<=p*k+r-c<digits.bit_length() and (digits>>(p*k+r-c))&1))
        tables.append(row)
    nodes=[1]
    ids={1:0}
    edges=[]
    bad=[]
    for mask in nodes:
        old=[i for i in range(maxc+1) if mask>>i&1]
        labels=[]
        for table in tables:
            dest=0
            for j in old:
                dest|=table[j]
            if dest not in ids:
                ids[dest]=len(nodes)
                nodes.append(dest)
            labels.append(ids[dest])
        edges.append(labels)
        bad.append(tuple(r for r in range(1,p) if nodes[labels[r]]%2==0))
    # Relevant states are the reachable states from which a nonzero terminal digit can reject.
    rev=[set() for _ in nodes]
    for i,row in enumerate(edges):
        for dest in row:
            rev[dest].add(i)
    useful=set(i for i,row in enumerate(bad) if row)
    scan=list(useful)
    while scan:
        i=scan.pop()
        for prev in rev[i]-useful:
            useful.add(prev)
            scan.append(prev)
    if not useful:
        return 0,len(nodes),None
    # Remove sinks in the useful subgraph; survivor cycles give infinitely many omissions.
    to={i:set(edges[i])&useful for i in useful}
    leaves=deque(i for i in useful if not to[i])
    largest={}
    while leaves:
        i=leaves.popleft()
        options=list(bad[i])
        for r,j in enumerate(edges[i]):
            if j in largest:
                options.append(r+p*largest[j])
        largest[i]=max(options)
        for prev in rev[i]&useful:
            to[prev].remove(i)
            if not to[prev]:
                leaves.append(prev)
    if len(largest)==len(useful):
        return largest[0]+1,len(nodes),None
    # A reachable cycle and a path to a rejecting final digit certify an infinite family.
    survivors=useful-set(largest)
    v=next(iter(survivors))
    seen={}
    run=[]
    while v not in seen:
        seen[v]=len(run)
        r,v=next((r,j) for r,j in enumerate(edges[v]) if j in survivors)
        run.append(r)
    cycle=tuple(run[seen[v]:])
    def path(start,stop):
        queue=deque([(start,())]);visited={start}
        while queue:
            u,word=queue.popleft()
            if stop(u):
                return word,u
            for r,j in enumerate(edges[u]):
                if j not in visited:
                    visited.add(j);queue.append((j,word+(r,)))
        raise AssertionError('missing path')
    head,_=path(0,lambda x:x==v)
    tail,final=path(v,lambda x:bool(bad[x]))
    return None,len(nodes),(head,cycle,tail+(bad[final][0],))


def main():
    for p,h in ((2,35),(3,35),(3,55),(3,65),(3,325),(5,7),(7,15),(23,174)):
        f,states,word=grid_language(p,divisors(h))
        print('base core conductor automaton_states pumped_LSD_word',p,h,f,states,word,flush=True)
        if f is not None:
            assert f=={(2,35):0,(3,35):3,(3,55):23,(3,65):12,(3,325):12,(23,174):46}[(p,h)]
        else:
            assert word[1] and word[2][-1]!=0
            for n in range(5):
                code=word[0]+n*word[1]+word[2]
                target=sum(r*p**i for i,r in enumerate(code))
                if target>2000000:
                    continue
                cap=(1<<(target+1))-1;bits=1
                for d in divisors(h):
                    while d<=target:
                        bits=(bits|bits<<d)&cap;d*=p
                assert not (bits>>target)&1


if __name__=='__main__':
    main()
