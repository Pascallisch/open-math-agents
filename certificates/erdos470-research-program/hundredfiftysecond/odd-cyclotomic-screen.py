from functools import cache
from math import prod,isqrt
import sys

P=(89,97)
S={p:{a*a%p for a in range(1,p)} for p in P}
@cache
def factors(n):
    rr=[];c=2
    while c*c<=n:
        if n%c==0:
            j=0
            while n%c==0:n//=c;j+=1
            rr.append((c,j))
        c+=1
    if n>1:rr.append((n,1))
    return rr

def char(x,p):
    x%=p
    return 0 if x==0 else (1 if x in S[p] else -1)

ordp={p:{r:next(j for j in range(1,p) if pow(r,j,p)==1) for r in range(1,p)} for p in P}
@cache
def mobdivs(w):
    d=[w]
    for l,a in factors(w):d+=[x//l for x in d]
    return tuple(d)

def signs(w,p):
    u=w
    while u%p==0:u//=p
    if u!=w:
        return {r:(0 if o==u else 1) for r,o in ordp[p].items()}
    D=mobdivs(w)
    ans={}
    for r,o in ordp[p].items():
        if w==o:ans[r]=0;continue
        s=1
        for d in D:
            if d%o:s*=char(pow(r,d,p)-1,p)
            else:s*=char(d*r**((d-1)%2),p)
        ans[r]=s
    return ans

@cache
def bitmask(w):
    a,b=(signs(w,p) for p in P)
    plus=sum(1<<(y-1) for y in range(1,97) if b[y]==1)
    minus=sum(1<<(y-1) for y in range(1,97) if b[y]==-1)
    return sum((plus if sg==1 else minus if sg==-1 else 0)<<((x-1)*96) for x,sg in a.items())

@cache
def allowed(w):
    if w==1:return (1<<(88*96))-1
    s=-1
    for p,e in factors(w):
        s&=allowed(w//p)
        if not s:return 0
    return s&bitmask(w)

if __name__=='__main__':
    lim=int(sys.argv[1]) if len(sys.argv)>1 else 5000
    minimal=[]
    for m in range(2,lim+1,2):
        if any(m%n==0 for n in minimal):continue
        if not allowed(m):minimal.append(m)
    print('through',lim,'divisibility-minimal even forbidden successors:',minimal[:150], 'total',len(minimal))
    for m in [2,6,12,24,48,96,132,264,528,1056]:
        print(m,allowed(m).bit_count())
