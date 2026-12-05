"""Draft: smallest value in each hole residue across all positive heights."""
from pathlib import Path
from heapq import heappush,heappop
import runpy
d=runpy.run_path(str(Path(__file__).parents[1]/'hundredseventythird/orbit-test.py'))
H,S,Z=d['H'],d['S'],d['Z'];M=H+S;sing=d['singleton']

def floor(q,A,T,m):
    best={};path={};heap=[]
    # Z has no 210 multiple at height zero. A repeats at every height≥1.
    for src,h in [(Z,0),(A,1)]:
        for x in src:
            r=x%m
            if r not in best or x<best[r]:
                best[r]=x;path[r]=(h,(x,))
                heappush(heap,(x,r))
    while heap:
        x,r=heappop(heap)
        if x!=best[r]:continue
        if r==0:
            return x,path[r]
        for t in T:
            y=q*x+t;v=y%m
            if v not in best or y<best[v]:
                best[v]=y
                h,chain=path[r];path[v]=(h+1,chain+(t,))
                heappush(heap,(y,v))
    return None

if __name__=='__main__':
    for q in (786887,786941,786959,786971):
        A,T,K=sing(H,S,q,Z)
        best=floor(q,A,T,210)
        one=A|{q*z+t for z in Z for t in T}
        S1=M+q*S;S2=M+q*S1
        oneholes=sorted({h for z in one for h in (z,S1-z) if h%210==0})
        assert best and best[0]<S2//2
        # This is a representability interval, not a numerical equality test.
        print('q',q,'minimum lower-210 across heights',best,'height1 full first 210',oneholes[:1],
              'uniform certified positive E cutoff inclusive:',min(S1,oneholes[0]-1 if oneholes else S1,best[0]-1))
