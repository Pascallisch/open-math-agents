"""All-digit bitset cross-check; no interval compression or import of main algorithm."""
from collections import deque
from functools import cache
from math import isqrt

def reachable(H,q,d):
    ds=[j for j in range(1,H+1) if H%j==0]
    M=sum(ds); S=M-H
    P=1
    for a in ds[:-1]:P|=P<<a
    Y=P|(P<<H); B=M//(q-1)
    assert (M+B)//q<=B
    digits=(1<<q)-1
    def shift(a,s):return a<<s if s>=0 else a>>-s
    def backrotate(a,t):
        return ((a>>t) | (a<<(q-t))) & digits if t else a
    perm=[[shift(Y,i-q*j)&digits for i in range(B+1)] for j in range(B+1)]
    @cache
    def partition(a):
        parts={0:digits}
        for j,inputs in enumerate(perm):
            selector=0
            for i in range(B+1):
                if a>>i&1:selector|=inputs[i]
            out={}
            for k,s in parts.items():
                if s&selector:out[k|(1<<j)]=s&selector
                if s&~selector:out[k]=s&~selector
            parts=out
        return parts
    @cache
    def covered(a,delta):
        out=0
        for i in range(B+1):
            if a>>i&1:out|=shift(P,i-delta)
        return out
    start=(1,1,d,0,0)
    queue=deque([(start,0)])
    seen={start}; reached=set()
    while queue:
        (a,b,t,z,cmp),height=queue.popleft()
        n,m=divmod(M+z,q)
        smaller=(1<<m)-1;equal=1<<m;higher=digits^(smaller|equal)
        # Position bits mark every input digit giving this pair of carry
        # masks, plus-one carry, and lexicographic comparison outcome.
        no=(1<<(q-t))-1
        for i,mask_i in partition(a).items():
            for j,mask_j in partition(b).items():
                common=mask_i&backrotate(mask_j,t)
                if not common:continue
                for k,mask_t in ((0,no),(1,digits^no)):
                    part=common&mask_t
                    if not part:continue
                    for comp,mask_order in ((-1,smaller),(cmp,equal),(1,higher)):
                        out=(i,j,k,n,comp)
                        if out in reached or not part&backrotate(mask_order,t):continue
                        reached.add(out)
                        top=S+n-k-(comp>0)
                        if top>=0 and ((1<<(top+1))-1)&~(covered(i,0)|covered(j,k)):
                            return height+1,len(reached)
                        if out not in seen:
                            seen.add(out);queue.append((out,height+1))
    return None,len(reached)

if __name__=='__main__':
    H=906465;s=786975;n=0
    for q in range(s-230,s+60):
        if any(q%d==0 for d in range(2,isqrt(q)+1)):continue
        a=reachable(H,q,1);b=reachable(H,q,2)
        assert a[0]==b[0]==(None if q<=786971 else 1)
        print(q,a,b);n+=1
    assert n==19
