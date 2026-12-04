"""Independently intersect local divisibility lattices and bound the full abundancy."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, prod
import json

from sympy import Matrix, discrete_log, isprime, primitive_root
from sympy.matrices.normalforms import hermite_normal_form


def columns(n):
    return tuple(tuple(int(i == j) for i in range(n)) for j in range(n))


def bezout(a,b):
    x,y,u,v=1,0,0,1
    while b:
        k,r=divmod(a,b)
        a,b=b,r
        x,u=u,x-k*u
        y,v=v,y-k*v
    return a,x,y


def kernel(row,m):
    """First convert a row to (g,0,...,0) with unimodular column operations."""
    row=tuple(x%m for x in row)
    B=list(columns(len(row)))
    lead=row[0]
    for j,b in enumerate(row[1:],1):
        if not b:continue
        d,x,y=bezout(lead,b)
        A,V=B[0],B[j]
        B[0]=tuple(x*u+y*v for u,v in zip(A,V))
        B[j]=tuple((-b//d)*u+(lead//d)*v for u,v in zip(A,V))
        lead=d
    index=m//gcd(lead,m)
    B[0]=tuple(index*x for x in B[0])
    return index,tuple(B)


def linear(w,B):
    return tuple(sum(a*b for a,b in zip(w,col)) for col in B)


def impose(B,row,m):
    idx,K=kernel(row,m)
    if idx==1:return B
    X=hermite_normal_form(Matrix(B).T*Matrix(K).T)
    return tuple(tuple(map(int,c)) for c in X.T.tolist())


def digits(Q,B,p,e):
    modulus=p**e
    values=[prod(pow(q,v,p*modulus) for q,v in zip(Q,c)) % (p*modulus)-1 for c in B]
    assert all(t%modulus==0 for t in values)
    return tuple(t//modulus for t in values)


def pool(Q,bound,exp):
    smooth={2}
    for q in Q:
        for d in tuple(smooth):
            while d<=bound//q:
                d*=q
                smooth.add(d)
    tail=prod(Fraction(q,q-1) for q in Q[1:])-sum(Fraction(1,m) for m in smooth)
    P=tuple(sorted(m-1 for m in smooth if m-1 not in Q and isprime(m-1)))
    assert set(exp)<=set(P) and 0<=tail<1
    weights={p:Fraction((p**(exp.get(p,1)+1)-1)//(p-1),p**exp.get(p,1)) for p in P}
    return P,weights,prod(weights.values())/(1-tail)


@lru_cache(maxsize=20000)
def logs(Q,p):
    g=int(primitive_root(p))
    row=tuple(int(discrete_log(p,q%p,g)) for q in Q)
    assert all(pow(g,d,p)==q%p for q,d in zip(Q,row))
    return row


class Verifier:
    def __init__(self,Q,exp,bound,root):
        self.Q,self.exp,self.root=Q,exp,root
        self.P,self.weights,self.cap=pool(Q,bound,exp)
        self.visits=0
        self.open=0
        self.example=None

    def split(self):
        # Projective representatives with their last nonzero coordinate normalized to one.
        f=self.weights
        if self.exp.get(5,1)>1 or 5 not in f or self.cap>2*f[5]:
            yield (),frozenset()
            return
        for j in range(len(self.Q)):
            for prefix in product(range(5),repeat=j):
                v=(*prefix,1,*((0,)*(len(self.Q)-j-1)))
                t=prod(q**e for q,e in zip(self.Q,v))
                if pow(t,4,25)==1:continue
                ban=frozenset(p for p in self.P if p%5==1 and pow(t,(p-1)//5,p)!=1)
                if self.cap>2*prod(f[p] for p in ban):
                    yield v,ban

    @lru_cache(maxsize=2000)
    def basis(self,H,v):
        n=len(self.Q)
        B=tuple(tuple(self.root*x for x in c) for c in columns(n))
        if v:
            j=next(j for j,x in enumerate(v) if x)
            for i in range(n):
                if i==j:continue
                w=tuple(v[j] if k==i else -v[i] if k==j else 0 for k in range(n))
                B=impose(B,linear(w,B),5)
        for p in H:
            B=impose(B,linear(logs(self.Q,p),B),p-1)
            for e in range(1,self.exp.get(p,1)):
                B=impose(B,digits(self.Q,B,p,e),p)
        return B

    def close(self,H,D,v):
        Q,E,f=self.Q,self.exp,self.weights
        H,D=set(H),set(D)
        while not H & D:
            key=tuple(sorted(H))
            N=prod(p**E.get(p,1) for p in H)
            S=prod((p**(E.get(p,1)+1)-1)//(p-1) for p in H)
            if S==2*N+2:raise ArithmeticError(('check witness',N,key))
            if S>=2*N:return
            for p in self.P:
                if p in H or p in D:continue
                t=p**E.get(p,1)
                excess=S*((p*t-1)//(p-1))-2*N*t
                if excess==2:raise ArithmeticError(('check witness',N*t,key,p))
                if excess>2:D.add(p)
            B=self.basis(key,v)
            rows={p:digits(Q,B,p,E.get(p,1)) for p in H}
            if any(not any(w) for w in rows.values()):return
            added=set()
            for p in self.P:
                if p in H:continue
                idx,K=kernel(linear(logs(Q,p),B),p-1)
                if idx==1:
                    if p in D:return
                    added.add(p)
                if p in D:continue
                if any(idx%r==0 and not any(x%r for x in linear(w,K)) for r,w in rows.items()):
                    D.add(p)
                    continue
                fermat=tuple((pow(q,p-1,p*p)-1)//p for q in Q)
                if not any(z%p for z in linear(fermat,B)):
                    D.add(p)
            hi=self.cap/prod(f[p] for p in D)
            if hi<=2:return
            added.update(p for p in self.P if p not in D and hi<=2*f[p])
            if not added-H:return frozenset(H),frozenset(D)
            H.update(added)

    def visit(self,H,D,v,left):
        self.visits+=1
        live=self.close(H,D,v)
        if live is None:return
        H,D=live
        p=next((p for p in self.P if p not in H and p not in D),None)
        if not left or p is None:
            self.open+=1
            if self.example is None:self.example={'forced':sorted(H),'next':p}
            return
        self.visit(H|{p},D,v,left-1)
        self.visit(H,D|{p},v,left-1)

    def run(self,depth):
        count=0
        H=frozenset(set(self.exp)|{p for p in self.P if self.cap<=2*self.weights[p]})
        if self.cap>2:
            for v,D in self.split():
                count+=1
                self.visit(H,D,v,depth)
        return {'classes':count,'visits':self.visits,'open':self.open,'example':self.example}


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('lam',type=int,help='zero selects the three-output support')
    ap.add_argument('--bound',type=int,default=1_000_000)
    ap.add_argument('--depth',type=int,default=3)
    ap.add_argument('--v5',type=int,choices=[1,3],default=1)
    ap.add_argument('--v7',type=int,choices=[1,2],default=1)
    par=ap.parse_args()
    Q=(2,3,13,19)
    if par.lam:
        assert par.lam not in Q and isprime(par.lam) and (par.v5,par.v7)==(1,1)
        Q=(*Q,par.lam)
    e={} if par.lam else {5:par.v5,7:par.v7,11:1}
    out=Verifier(Q,e,par.bound,1 if par.lam else 2).run(par.depth)
    print(json.dumps({'parameters':vars(par),'result':out}),flush=True)
