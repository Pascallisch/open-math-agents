"""Independent check for all abundant 3-free square inputs with coprime output in two palettes."""
from pathlib import Path
from bisect import bisect_left,bisect_right
from functools import lru_cache
from math import gcd,isqrt,prod
from fractions import Fraction
from collections import Counter
P=100000
L=P+10001
a=bytearray(b'\1')*L;a[:2]=b'\0\0'
for p in range(2,isqrt(L-1)+1):
    if a[p]:a[p*p::p]=b'\0'*((L-1-p*p)//p+1)
primes=[p for p in range(5,L) if a[p]]
stop=bisect_left(primes,P)
assert len(primes)-stop>40
mindex=prod(Fraction(p,p-1) for p in primes[:6])
palette=(('odd j',6*10**43,{1,5,7,11},(3,27)),
         ('even j',2*10**45,{1,11,17,19},(9,81)))
for case,B,split,Es in palette:
    bad=tuple(p for p in primes if p<=503 and p%24 not in split)
    @lru_cache(None)
    def admit(p,e):
        # Independent modular computation of the whole geometric sum.
        W=24*(p-1)
        mod24=(pow(p,e+1,W)-1)%W//(p-1)
        return mod24 in split and all((e+1)%r if p%r==1 else pow(p,e+1,r)!=1 for r in bad)
    local=[]
    for p in primes:
        if p>=10001:break
        e=next((i for i in range(2,62,2) if admit(p,i)),62)
        local.append(p**e)
    local.sort()
    assert local[6]<10001**2
    C7=prod(local[:7]);k=0;N0=1
    while N0*P**2<=B:N0*=P**2;k+=1
    assert B<C7*P**4 and mindex<2*Fraction(P-1,P)**k
    calls=Counter();exact=Counter();potentials=[];local_survivors=[]
    def after(i,room):
        n,d=1,1
        for p in primes[i:]:
            if n*p*p>room:break
            n*=p*p;d*=p*(p-1)
        return n,d
    def finish(A,S,last,room):
        d=2*A-S
        # Verify restricted native terminal inversions separately.
        for E in Es:
            pmax=(2*A)//d
            for p in {pmax,*range(5,E//d+1,2)}:
                if p<5 or p%2==0 or p<=last or p*p>room:continue
                ell=2*A-d*p
                if ell<=0 or (S+E*(p-1))%ell:continue
                q=(S+E*(p-1))//ell
                if q>room:continue
                t=q;e=0
                while t>1 and t%p==0:t//=p;e+=1
                if t==1 and e>=2 and not e%2 and (p>=P or admit(p,e)):
                    exact[E]+=1
        # Minimal abundant unitary square divisor: all its proper unitary
        # nodes are deficient, but smaller heights at its final prime need
        # not be unitary. Cover every even height on each possible final base.
        pm=min((2*A-1)//d,isqrt(room))
        calls['max final prime cap']=max(pm,calls['max final prime cap'])
        if pm>=L:raise ValueError(('Need larger exact prime table',pm))
        for p in primes[bisect_right(primes,last):bisect_right(primes,pm)]:
            if S%p==0:continue
            calls['final prime tests']+=1
            ell=2*A-d*p
            Q=p*p;e=2
            while Q<=room:
                if ell*Q>S:
                    calls['positive final even heights']+=1
                    if admit(p,e):
                        U=(p*Q-1)//(p-1)
                        if gcd(A,U)==1:
                            E=(ell*Q-S)//(p-1)
                            assert E==S*U-2*A*Q and E>0
                            assert E%2
                            local_survivors.append((A,Q,p,e,E))
                            k0=0;t=E
                            while t%3==0:t//=3;k0+=1
                            if t==1:potentials.append((A,Q,p,e,E))
                e+=2;Q*=p*p
    def walk(A,S,i,last):
        calls['nodes']+=1
        if S>=2*A:calls['nondeficient']+=1;return
        if gcd(A,S)!=1:calls['gcd']+=1;return
        room=B//A
        finish(A,S,last,room)
        for k0 in range(i,stop):
            p=primes[k0]
            limit=room//((p+2)**2)
            if p*p>limit:break
            x,y=after(k0,room)
            if S*x<=2*A*y:calls['index']+=1;break
            if S%p==0:continue
            Q=p*p;e=2
            while Q<=limit:
                if admit(p,e):walk(A*Q,S*((p*Q-1)//(p-1)),k0+1,p)
                Q*=p*p;e+=2
    walk(1,1,0,1)
    assert not exact and not potentials, (case,exact,potentials)
    if local_survivors:
        inert=1093
        assert all(inert%d for d in range(2,isqrt(inert)+1)) and inert%24 not in split
        assert all((E+2*A*Q)%inert==0 for A,Q,p,e,E in local_survivors)
        print('literal residual rows ruled out by certified inert output',inert,len(local_survivors))
        for A,Q,p,e,E in local_survivors:
            print('rejected certificate',A,Q,p,e,E)
    got=(calls['nodes'],calls['gcd'],calls['nondeficient'],calls['index'])
    assert got==((259,36,0,185) if case=='odd j' else (336,5,0,270))
    print(case,'B',B,'shell cap',k,'C7',C7,'matching nodes',got)
    print('all even-height final checks:',dict(calls),'local-only controls rejected',len(local_survivors),'power-of-three candidates',len(potentials))
# Synthetic exact inverse at L>=d, with an actual square cofactor.
A=2613444058225; S=5030401289571; p=23; Q=p*p;d=2*A-S
E=S*(Q+p+1)-2*A*Q;ell=2*A-d*p
assert p<2*A//d and ell>=d and p<=E//d
assert ell*Q==S+E*(p-1)
print('positive non-floor control:',A,p,Q,E)
