"""Exact closed three-tail event polytopes: independent vertices and projection."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

X=((1,0,0),(0,1,0),(0,0,1))
ORDERS=tuple(o for o in permutations(range(6))
             if o.index(0)<o.index(1)<o.index(2)
             and all(o.index(i)<o.index(i+3) for i in range(3)))


def add(u,v):return tuple(a+b for a,b in zip(u,v))
def minus(u,v):return tuple(a-b for a,b in zip(u,v))
def mult(n,v):return tuple(n*a for a in v)


def chronological_rows(abc,order):
    ev=X+tuple(mult(a+1,x) for a,x in zip(abc,X))
    rows=[minus(X[1],X[0]),minus(X[2],X[1]),minus((39,0,0),abc)]
    rows.extend(minus(ev[v],ev[u]) for u,v in zip(order,order[1:]))
    D=(1,0,0)
    for i in order:
        rows.append(minus(D,ev[i]))
        D=add(D,X[i] if i<3 else mult(abc[i-3]-1,X[i-3]))
    return rows


def actual_vertices(rows):
    """Two-line intersections c + a*y + b*z >= 0."""
    points=[]
    for (c,a,b),(d,e,f) in combinations(rows,2):
        t=a*f-b*e
        if not t:continue
        y,z=b*d-c*f,c*e-a*d
        if t<0:t,y,z=-t,-y,-z
        if all(c*t+a*y+b*z>=0 for c,a,b in rows):
            points.append((F(y,t),F(z,t)))
    return points


def project_u(rows):
    """Eliminate v from c+a*u+b*v >= 0, then find interval of u."""
    pos=[r for r in rows if r[2]>0]
    neg=[r for r in rows if r[2]<0]
    scalar=[(c,a) for c,a,b in rows if not b]
    scalar.extend((b*d-f*c,b*e-f*a) for c,a,b in pos for d,e,f in neg)
    lo,hi=None,None
    for c,a in scalar:
        if not a:
            if c<0:return None
            continue
        cut=F(-c,a)
        if a>0:lo=cut if lo is None else max(lo,cut)
        else:hi=cut if hi is None else min(hi,cut)
    if lo is not None and hi is not None and lo>hi:return None
    return lo,hi


def projection_rows(abc,order):
    """Independently regenerate rows from prior block-state counts."""
    rows=[(-1,1,0),(0,-1,1),(39-abc[0],-abc[1],-abc[2])]
    previous=(0,0,0)
    stage=[0,0,0]
    for e in order:
        i=e%3
        height=tuple((abc[i]+1 if e>=3 else 1)*int(i==j) for j in range(3))
        rows.append(tuple(a-b for a,b in zip(height,previous)))
        previous=height
        ordered=[(abc[j] if v==2 else v) for j,v in enumerate(stage)]
        ordered[0]+=1
        rows.append(tuple(a-b for a,b in zip(ordered,height)))
        stage[i]+=1
        assert stage[i]<=2
    return rows


def analyze(abc,order,den=None):
    cr=chronological_rows(abc,order)
    pr=projection_rows(abc,order)
    if den is not None:
        cr=[(den*c+int(i==2 or i>=8),den*a,den*b) for i,(c,a,b) in enumerate(cr)]
        pr=[(den*c+int(i==2 or i>=4 and i%2==0),den*a,den*b) for i,(c,a,b) in enumerate(pr)]
    vv=actual_vertices(cr)
    yy=project_u(pr)
    assert bool(vv)==(yy is not None)
    if not vv:return None
    zz=project_u([(c,b,a) for c,a,b in pr])
    b,c=abc[1:]
    # Substitute z=(w-b*y)/c and project to w=b*y+c*z.
    ww=project_u([(C*c,B,A*c-B*b) for C,A,B in pr])
    intervals=tuple((min(s),max(s)) for s in ([y for y,z in vv],
                    [(z) for y,z in vv],[(b*y+c*z) for y,z in vv]))
    assert (yy,zz,ww)==intervals
    return (yy,zz,tuple(w+abc[0] for w in ww))


if __name__=='__main__':
    assert len(ORDERS)==15
    trials=nonempty=0
    profiles={}
    relaxed={}
    nonempty_relaxed=0
    for abc in product(range(2,35,2),repeat=3):
        if sum(abc)>38:continue
        for o in ORDERS:
            trials+=1
            ans=analyze(abc,o)
            if ans is not None:
                nonempty+=1
                profiles.setdefault(abc,[]).append(ans)
            ret=analyze(abc,o,100)
            if ret is not None:
                nonempty_relaxed+=1
                relaxed.setdefault(abc,[]).append(ret)
    assert (trials,nonempty,len(profiles))==(14535,83,34)
    assert max(map(sum,profiles))==18
    assert tuple(max(a[i] for a in profiles) for i in range(3))==(12,10,6)
    assert tuple(max(v[i][1] for L in profiles.values() for v in L) for i in range(3))==(2,5,32)
    print(f'{trials} exact schedule tests; {nonempty} nonempty closed order cells; {len(profiles)} ordered height triples')
    print('max total height 18; coordinate maxima 12, 10, 6; y<=2, z<=5, weighted height<=32')
    assert relaxed.keys()==profiles.keys() and nonempty_relaxed==83
    eff=tuple(max(v[i][1] for L in relaxed.values() for v in L) for i in range(3))
    assert eff==(F(201,100),F(301,60),F(802,25))
    print('same 34 profiles and 83 order cells with 1/100 slack; relaxed maxima:', *(str(r) for r in eff))
    print(' a  b  c    log(q)/log(p)    log(r)/log(p)     a+b*y+c*z')
    for abc, L in sorted(profiles.items()):
        fields=[str(min(v[i][0] for v in L))+'..'+str(max(v[i][1] for v in L)) for i in range(3)]
        print(' '.join(f'{a:2}' for a in abc),*(s.rjust(18) for s in fields))
