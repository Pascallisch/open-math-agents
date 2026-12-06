"""Two literal all-height branch checks, not the entire rank-13 profile."""
from math import gcd,isqrt,prod

def trial(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def lucas(n,g,cert):
    assert prod(p**a for p,a in cert)==n-1
    assert all(trial(p) for p,a in cert)
    assert pow(g,n-1,n)==1
    assert all(gcd(pow(g,(n-1)//p,n)-1,n)==1 for p,a in cert)

def data(p):
    P=prod(p);Q=prod(q+1 for q in p)
    A=105*P-104*Q;C=8*Q;U=104*Q
    assert A%13 and all(trial(q) and all(q%p0!=p0-1 for p0 in (5,7,13)) for q in p)
    if A<0:
        top=(C-1)//(-A)
    else:
        top=C*(U//A+1)
        u0=max(p[-1]+1,U//A+1);u1=2*U//A+1
        if u0<=u1:
            v1=(U*(u0+1)-1)//(A*u0-U)
            top=max(top,C*(u1+1)*(v1+1)-3)
    pools=[];x=169
    while x<=top:
        M=105*x*P;S=(208*x-16)*Q
        assert S%6==0 and (2*M-S)%6==0
        if gcd(2*M,S)==6 and 2*M>S:
            pools.append((x,M,S))
        x*=169
    return top,pools

p=(101,5801,18144527)
top,pool=data(p)
assert top==169 and len(pool)==1
x,M,S=pool[0]
s=S//6;D=(2*M-S)//6;T=M//3*s+D
factors=[57374437,1028074739911,67035700739899]
assert T==prod(factors)
assert trial(factors[0])
lucas(factors[1],14,[(2,1),(3,1),(5,1),(34269157997,1)])
lucas(factors[2],2,[(2,1),(3,2),(11,1),(338564145151,1)])
small=sorted([1,*factors])
assert all(p*q>isqrt(T) for i,p in enumerate(factors) for q in factors[i+1:])
assert [a%D for a in small]==[1,205,297,76] and (-s)%D==39
print(p,"height b=1 forced, four certified divisor tests, no pair")

p=(127,821,1993)
top,pool=data(p)
assert top==21176506174660507734368253 and len(pool)==11
counts=[]
for x,M,S in pool:
    s=S//6;D=(2*M-S)//6;T=M//3*s+D
    begin=max(p[-1]+1,s//D+1);end=(s+isqrt(T-1))//D
    n=0
    for u in range(begin+(begin%2==0),end+1,2):
        if not trial(u) or any(u%p0==p0-1 for p0 in (5,7,13)):
            continue
        n+=1
        f=D*u-s
        if T%f:continue
        v,rem=divmod(T//f+s,D)
        if rem or v<=u or v%2==0 or any(v%p0==p0-1 for p0 in (5,7,13)):continue
        assert not trial(v),(x,u,v)
    counts.append(n)
print(p,"11 complete height windows;",sum(counts),"fourth-prime tests, no pair",counts)
