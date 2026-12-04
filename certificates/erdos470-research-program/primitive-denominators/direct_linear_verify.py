"""Recover distinct coins representing the requested sum."""

def recover(ds, goal):
    ds=sorted(d for d in ds if d <= goal)
    partial=0
    # If an initial interval reaches goal, later coins are irrelevant.
    # Sparse initial prefixes are retained as exact sorted runs.
    stages=[[(0,0)]]
    for v in ds:
        shifted=[(x+v,min(y+v,goal)) for x,y in stages[-1] if x+v<=goal]
        arr=sorted(stages[-1]+shifted)
        nxt=[]
        for x,y in arr:
            if nxt and x<=nxt[-1][1]+1:
                nxt[-1]=(nxt[-1][0],max(nxt[-1][1],y))
            else:nxt.append((x,y))
        stages.append(nxt)
        if nxt[-1][1]==goal:break
    if stages[-1][-1][1]!=goal:return
    out=[]
    for i in range(len(stages)-1,0,-1):
        if not any(x<=goal<=y for x,y in stages[i-1]):
            v=ds[i-1]
            out.append(v)
            goal-=v
    assert goal==0
    return out
