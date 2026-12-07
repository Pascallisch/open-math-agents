"""Small exact controls for the T29 forced-denominator recursion; no census."""
from fractions import Fraction
from math import prod

def factor(n):
    out={}; d=2
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1; n//=d
        d=3 if d==2 else d+2
    if n>1:out[n]=out.get(n,0)+1
    return out

def vl(n,p):
    e=0
    while n%p==0:e+=1;n//=p
    return e

def index_block(p,a):return Fraction((p**(a+1)-1)//(p-1),p**a)

def solve(alpha,l,c):
    assert 1<alpha<3 and l>=3 and all(l%d for d in range(2,int(l**.5)+1))
    if alpha.numerator%2==0:return []
    if c:
        z=c+1
        while z%l==0:z//=l
        if z!=1:return []
    core={l:c} if c else {}
    for p,e in factor(alpha.denominator).items():
        if p==l or p%l==1:continue
        z=e+1
        while z%l==0:z//=l
        if z!=1:return []
        core[p]=e
    remaining=alpha
    for p,a in core.items():remaining/=index_block(p,a)
    K=c+vl(alpha.numerator,l)-vl(alpha.denominator,l)
    if K<0:return []
    result=[]
    def rec(q,budget,used):
        if budget==0:
            if q==1:result.append(dict(used))
            return
        if not 1<q<3:return
        eligible=[p for p in factor(q.denominator) if p%l==1 and p not in used]
        if not eligible:return
        p=min(eligible)
        for j in range(1,budget+1):
            used[p]=l**j-1
            rec(q/index_block(p,used[p]),budget-j,used)
            del used[p]
    rec(remaining,K,dict(core))
    return result

alpha=Fraction(7657,3675)
assert solve(alpha,3,2)==[{3:2,5:2,7:2}]
assert solve(Fraction(31,25),3,0)==[{5:2}]
assert solve(Fraction(2,1),3,0)==[]
alpha5=index_block(3,4)*index_block(11,4)
assert solve(alpha5,5,0)==[{3:4,11:4}]
print('PASS','3-square mixed, K=0, integer 2, 5-power mixed')
