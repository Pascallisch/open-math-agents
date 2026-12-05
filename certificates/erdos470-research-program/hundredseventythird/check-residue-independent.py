"""Independent true-coin checks, including a full carry graph for modulus three."""
from math import isqrt
from collections import deque
from functools import cache

def merge(ranges):
    out=[]
    for a,b in sorted(ranges):
        if out and a<=out[-1][1]+1:
            l,u=out[-1];out[-1]=(l,max(u,b))
        else:out.append((a,b))
    return out

H=906465
divs=sorted({u for j in range(1,isqrt(H)+1) if H%j==0 for u in (j,H//j)})
M=sum(divs);S=M-H
P=[(0,0)]
for a in divs[:-1]:P=merge(P+[(x+a,y+a) for x,y in P])
Y=merge(P+[(a+H,b+H) for a,b in P])

def contain(x,C):return any(a<=x<=b for a,b in C)

def full_graph(q,g=3,cap=None):
    "True radix representation with residue state; no singleton/fringe propagation lemma."
    C=M//(q-1);assert H%q and q%g and (M+C)//q==C
    breaks={0,q}
    for a,b in Y:
        for i in range(C+1):
            for j in range(C+1):
                breaks.add(max(0,min(q,a+i-q*j)))
                breaks.add(max(0,min(q,b+i-q*j+1)))
    for z in range(C+1):
        c=(M+z)%q
        breaks.update((c,c+1))
    br=sorted(breaks)
    digits=[a+r for a,b in zip(br,br[1:]) for r in range(min(g,b-a))]
    @cache
    def masks(mask,c):
        return frozenset(j for j in range(C+1) if any(contain(c+q*j-i,Y) for i in mask))
    @cache
    def good(mask,z,cmp,res,w):
        stop=S+z-(cmp>0)
        want=(-res*pow(w,-1,g))%g
        a=want
        for l,r in merge([(u+i,v+i) for i in mask for u,v in P]):
            if a<l:break
            if a<=r:a+=g*((r-a)//g+1)
        return a>stop
    start=(frozenset({0}),0,0,0,1)
    seen={start}; reached=set();todo=deque([(start,0)])
    while todo:
        (mask,z,cmp,res,w),k=todo.popleft()
        z2,m=divmod(M+z,q)
        for c in digits:
            cmp2=(c>m)-(c<m) or cmp
            out=(masks(mask,c),z2,cmp2,(res+w*c)%g,(w*q)%g)
            if out in reached:continue
            reached.add(out)
            if not good(*out):return k+1,len(reached)
            if out not in seen and (cap is None or k+1<cap): seen.add(out);todo.append((out,k+1))
    return None,len(reached)

bad={786887:(2,11764631077815),786941:(2,43443444619470),
     786959:(2,619319419845),786971:(1,67011945)}
found=[]
for q in range(786793,S+1):
    if any(q%d==0 for d in range(2,isqrt(q)+1)):continue
    step,count=full_graph(q)
    assert step==(1 if q in bad else None)
    print(q,'first mod-3 hole height and reached states',step,count)
    if q in bad:
        k,x=bad[q]
        assert full_graph(q,105,cap=k)[0]==k
        @cache
        def can(v,a):
            if a==0:return contain(v,P)
            u,c=divmod(v,q)
            return any(u>=j and contain(c+q*j,Y) and can(u-j,a-1) for j in range(M//q+1))
        total=S*q**k+M*(q**k-1)//(q-1)
        assert x%105==0 and 0<x*2<total and not can(x,k)
        assert M*(q**k-1)//(q-1) < (H-S)*q**k
        reflected=x if x%210==0 else total-x
        assert reflected%210==0 and not can(reflected,k)
        found.append((q,k,x,reflected))
assert len(found)==4
print('independent missing witnesses q,k,lower-105,full-210:',found)
