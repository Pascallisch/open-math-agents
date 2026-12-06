#!/usr/bin/env python3
"""Exact conservative offset table for the d(H)=4 two-tail certificate."""
S={0}
for d in (1,3,5,9,15,25,45,75,225):
    S |= {x+d for x in S}

def witnesses(T,D,G):
    a,b=(T+D)//2,(T-D)//2
    m=2*(T-3)
    out=[]
    for eps in (0,1):
        for x in sorted(S):
            y=m-eps-x
            if y not in S:
                continue
            z=4*(T-1-a*b)+a*x+b*y
            if z in S or z>=G:
                out.append((eps,x,y,z))
    return out

assert len(S)==326 and max(S)==403
for m in range(2,552,4):
    assert any(m-x in S and x>=m-x for x in S), m

for G in (552,553):
    failures=[]
    count=0
    for T in range(4,280,2):
        if 2*(T-3)>=G:
            continue
        for D in range(2,24,2):
            if (T-D)%4 or D==T:
                continue
            count+=1
            if not witnesses(T,D,G):
                failures.append((T,D))
    print('G',G,'cases',count,'failures',failures)
    if G==552:
        assert count==749 and not failures
    else:
        assert failures==[(6,22)]

assert 4*(2*552+2)**2+552+4 == 4893500 < 868538925
