"""Exact two-part arbitrary-support replay at E=5 or 7."""
from bisect import bisect_left,bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd,isqrt,prod
import sys
E=int(sys.argv[1]);B=int(sys.argv[2]);P=int(sys.argv[3])
assert E in (5,7) and P>=100
m=8*E
def jac(a,n):
    assert n>0 and n%2
    a%=n; z=1
    while a:
        while not a%2:
            a//=2
            if n%8 in (3,5):z=-z
        if a%4==n%4==3:z=-z
        a,n=n%a,a
    return z if n==1 else 0
class_ok={r for r in range(1,m,2) if jac(-2*E,r)==1}
K=0;z=1
while z*P*P<=B:K+=1;z*=P*P
def sieve(top):
    f=bytearray(b'\1')*(top+1);f[:2]=b'\0\0'
    for p in range(2,isqrt(top)+1):
        if f[p]:f[p*p::p]=b'\0'*((top-p*p)//p+1)
    return [p for p in range(3,top+1,2) if f[p]]
ps=[p for p in sieve(P+10001) if p!=E]
lim=bisect_left(ps,P)
assert len(ps)-lim>len(str(B))*2
bad=[q for q in sieve(599) if q%m not in class_ok]
def allowed(p,e):
    den=p-1
    if (pow(p,e+1,m*den)-1)%(m*den)//den not in class_ok:return False
    return all((e+1)%q if p%q==1 else pow(p,e+1,q)!=1 for q in bad)
@lru_cache(None)
def options(p,e):return allowed(p,e)
def cap(i,room):
    n,d=1,1
    for j in range(i,len(ps)):
        p=ps[j]; pp=p*p
        if n*pp>room: break
        n*=pp;d*=p*(p-1)
    return n,d

C=Counter()
threshold=2*Fraction(P-1,P)**K
shell=[]
def find_shell(A,S,i):
    C['shell visited']+=1
    if S>=2*A or gcd(A,S)>1:return
    a,b=threshold.numerator,threshold.denominator
    if S*b>A*a:shell.append((A,S))
    room=(B//(P**4))//A
    for j in range(i,lim):
        p=ps[j]
        if p*p>room:break
        n,d=cap(j,room)
        if b*S*n<=a*A*d:break
        if S%p==0:continue
        Q=p*p;e=2
        while Q<=room:
            if options(p,e):find_shell(A*Q,S*((p*Q-1)//(p-1)),j+1)
            Q*=p*p;e+=2

find_shell(1,1,0)
print('E',E,'B',B,'cut',P,'outside cap',K,'shell cap',B//P**4,'shell visits',C['shell visited'],'survivors',shell[:8],len(shell),flush=True)
if shell:raise SystemExit(4)

final_caps=[]
residual=[]
def terminal(A,S,room,last):
    d=2*A-S
    hi=(2*A-1)//d
    final_caps.append(min(hi,isqrt(room)))
    vals={2*A//d,*range(3,E//d+1,2)}
    for p in vals:
        if p<=last or p%2==0 or p==E or p*p>room:continue
        ell=2*A-d*p
        num=S+E*(p-1)
        if ell<=0 or num%ell:continue
        Q=num//ell
        if Q>room:continue
        e=0;w=Q
        while w>1 and w%p==0:w//=p;e+=1
        if w!=1 or e<2 or e%2:continue
        if not options(p,e):continue
        C['formal fixed E terminals']+=1
        residual.append((A,S,p,e,Q))
def dfs(A,S,i,last):
    C['main nodes']+=1
    if S>=2*A:C['nondeficient']+=1;return
    if gcd(A,S)>1:C['gcd']+=1;return
    room=B//A
    terminal(A,S,room,last)
    for j in range(i,lim):
        p=ps[j];c=room//(p+2)**2
        if p*p>c:break
        n,d=cap(j,room)
        if S*n<=2*A*d:C['index']+=1;break
        if S%p==0:continue
        Q=p*p;e=2
        while Q<=c:
            if options(p,e):dfs(A*Q,S*((p*Q-1)//(p-1)),j+1,p)
            Q*=p*p;e+=2
dfs(1,1,0,1)
print('exact main receipt',dict(C),'max final-prime cap',max(final_caps),'residual',residual)
if residual:raise SystemExit(5)
