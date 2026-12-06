"""Independent exact audit of Dot's anchor optimizations and the interior rule."""
from fractions import Fraction as Q
from math import prod
from random import Random
rng=Random(296)
ps=[3,5,7,11,13,17,19,23]
def v(n):return (n&-n).bit_length()-1
anchored=interior=ties=sets=0
for trial in range(32):
    p=ps[:rng.randrange(5,9)]
    e=[rng.randrange(1,7) for _ in p]
    A=[t**a for t,a in zip(p,e)]
    U=[(t*b-1)//(t-1) for t,b in zip(p,A)]
    N=prod(A);s=prod(U)
    if s<=2*N:continue
    k=len(p);univ=(1<<k)-1
    x0=v(s);cx=list(map(v,U));cy=[v(t-1) for t in p]
    c=[a+b for a,b in zip(cx,cy)]
    w=[Q(q,t-1) for q,t in zip(A,p)]
    z=[Q(t*q,t*q-1) for t,q in zip(p,A)]
    w1=[x/2**b for x,b in zip(w,cx)];w2=[x*2**b for x,b in zip(w,cy)]
    def inds(S):return [i for i in range(k) if S>>i&1]
    def subs(S):
        m=S
        while True:
            yield m
            if m==0:return
            m=(m-1)&S
    def prefixes(required,allowed,base):
        free=[i for i in inds(allowed^required) if base[i]>1]
        assert all(base[i]>z[i] for i in free)
        free.sort(key=lambda i:(z[i]-1)/(base[i]-1))
        out={required};m=required
        for i in free:m|=1<<i;out.add(m)
        if not required:out.update(1<<i for i in inds(allowed))
        return out
    vals=[]
    for S in range(univ+1):
        J=inds(S);x=x0-sum(cx[i] for i in J);y=1+sum(cy[i] for i in J)
        W=prod(w[i] for i in J);Z=prod(z[i] for i in J)
        Hs=prod(U[i] for i in inds(univ^S))
        Hn=prod(A[i] for i in inds(univ^S))
        F=Hs*prod(p[i] for i in J)-2*Hn*prod(p[i]-1 for i in J)
        assert F>0 and F*W==s*Z-2*N
        assert v(F)==min(x,y) if x!=y else v(F)>=x+1
        score=(2**(min(x,y)+int(x==y)))*W-s*Z
        vals.append((x,y,score))
        ties+=int(x==y);sets+=1
    for S in range(univ+1):
        x,y,_=vals[S]
        if x<=y:
            cand=prefixes(S,univ,w1)
            truth=[S|m for m in subs(univ^S)]
            for need in (False,True):
                L=[m for m in truth if m or not need];C=[m for m in cand if m or not need]
                if L:assert max(vals[m][2] for m in L)==max(vals[m][2] for m in C)
            anchored+=1
        if y<=x:
            cand=prefixes(0,S,w2)|{S} # maximal equality anchor
            truth=list(subs(S))
            for need in (False,True):
                L=[m for m in truth if m or not need];C=[m for m in cand if m or not need]
                if L:assert max(vals[m][2] for m in L)==max(vals[m][2] for m in C)
            anchored+=1
    for _ in range(15):
        allowed=rng.randrange(1,univ+1)
        required=rng.choice(list(subs(allowed)))
        allset=[required|m for m in subs(allowed^required)]
        for need in (False,True):
            options=[m for m in allset if m or not need]
            if not options:continue
            opt=max(vals[m][2] for m in options)
            for m in options:
                if vals[m][2]!=opt:continue
                x,y,_=vals[m];d=y-x
                if d>0 and d>=max((c[i] for i in inds(m^required)),default=0):
                    assert m in prefixes(required,allowed,w1)
                    interior+=1
                if d<0 and -d>=max((c[i] for i in inds(allowed^m)),default=0):
                    assert m in prefixes(required,allowed,w2)
                    interior+=1
print(f'{sets} exact saturation products ({ties} ties), {anchored} anchored optima, and {interior} unrestricted-interior maximal subsets')
