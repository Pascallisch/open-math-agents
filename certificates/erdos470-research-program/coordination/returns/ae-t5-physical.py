#!/usr/bin/env python3
"""Thing 2: normalized support and actual excess controls for the sigma ratio."""
from math import gcd,prod
from itertools import combinations
K=3003**2
D=819
A=K//D
S=2*A-1
F=[(3,2),(7,2),(11,2),(13,2)]
def divisors(F):
    z=[1]
    for p,a in F:z=[r*p**i for r in z for i in range(a+1)]
    return sorted(z)
def factor(N):
    out=[]
    p=2
    while p*p<=N:
        if N%p==0:
            e=0
            while N%p==0:e+=1;N//=p
            out.append((p,e))
        p+=1
    if N>1:out.append((N,1))
    return out
def sig(N):return sum(divisors(factor(N)))
DIV=divisors(F)
assert sum(DIV)==S*D and 2*K-sum(DIV)==D
bits=1
for d in DIV:bits|=bits<<d
raw=bits.to_bytes((bits.bit_length()+7)//8,'little')
def mem(d):return (raw[d//8]>>(d%8))&1
def run(Z):
    b=(0,0)
    for x in sorted(Z):
        if x-1 in Z:continue
        y=x
        while y+1 in Z:y+=1
        b=max(b,(y-x+1,x))
    return b
def prefix(coins,cap):
    mask=(1<<(cap+1))-1
    P=[1]
    for d in coins:P.append((P[-1]|P[-1]<<d)&mask)
    return P
def witness(coins,limit,target):
    P=prefix(coins,limit)
    assert (P[-1]>>target)&1
    out=[]
    for i in reversed(range(len(coins))):
     d=coins[i]
     if target>=d and (P[i]>>(target-d))&1:
      out.append(d);target-=d
     else:assert (P[i]>>target)&1
    assert target==0
    return out
def test(P,n):
    N=K*prod(P); E=sum(DIV)*prod(p+1 for p in P)-2*N
    assert n>0 and K%n==E%n==0
    f=F+[(p,1) for p in P]
    for p,a in f:
     assert prod(sum(q**i for i in range(b+1-(q==p))) for q,b in f)<2*(N//p)
    e=E//n
    unit={j for j in range(sum(DIV)//n+1) if mem(n*j)}
    single_limit=sum(DIV)*(1+sum(P))
    print('P',P,'N,E',N,E,'n',n,'unit count',len(unit),'full span',sum(DIV)//n+1,'singleton ceiling',single_limit,flush=True)
    assert E>single_limit
    for x,y in combinations(P,2):
        g=gcd(n,x+y);W=(x+y)//g;M=(K//n)*g
        ds=divisors(factor(M)); Q=sum(ds); G=max(d-sum(ds[:i]) for i,d in enumerate(ds))
        bit=prefix(ds,Q)[-1]
        residue={}
        for j in sorted(unit):residue.setdefault(j%W,[]).append(j)
        for h in map(prod,combinations(P,2)):
         C={}
         kmin=max(0,(e-W*Q-max(unit)+h-1)//h)
         kmax=e//h
         for k in range(kmin,kmax+1):
          if k not in unit:continue
          r=e-h*k
          for j in residue.get(r%W,[]):
            b=(r-j)//W
            if 0<b<=Q:C.setdefault(b,(j,k))
         F0=set(C)|{Q-b for b in C}
         hit=[b for b in C if (bit>>b)&1]
         print('pair',x,y,'h',h,'W',W,'Q,G',(Q,G),'k-window',(kmin,kmax),'C',len(C),'runs',run(C),run(F0),'hits',len(hit),flush=True)
         if hit:
          b=min(hit);j,k=C[b]
          wr=witness(DIV,k*n,k*n)
          wj=witness(DIV,j*n,j*n)
          wb=witness(ds,b,b)
          coins=[d*h for d in wr]+wj+[d*(n//g)*x for d in wb]+[d*(n//g)*y for d in wb]
          assert sum(coins)==E and len(coins)==len(set(coins)) and all(d<N and N%d==0 for d in coins)
          print(' witness B,j,k',b,j,k,'coefficient digits',sorted(wb),'unit digits',sorted(wj),'reserved digits',sorted(wr),'raw coins',sorted(coins),flush=True)
P=[65951,65957,66071]
assert not mem(2)
for q,p in [(19,7),(19,11),(61,13)]:
    assert (1+p+p*p)%q==0 and len({1,p%q,p*p%q})==3
assert 7**2-11==2*19
for x,y in combinations(P,2):
    step=D*((x+y)//gcd(D,x+y))
    pairs=[(a,b) for a,b in combinations(DIV,2) if (b-a)%step==0]
    assert not pairs
    print('raw unit step',step,'eligible individual swaps',len(pairs))
test(P,819)
