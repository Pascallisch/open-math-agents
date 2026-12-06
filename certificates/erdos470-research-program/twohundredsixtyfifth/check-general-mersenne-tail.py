"""Replay both exact finite branches against direct small control products."""
from math import gcd, isqrt, prod
from itertools import combinations

def prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))

def factors(n):
    n=abs(n)
    out=[]
    for p in range(2,isqrt(n)+1):
        if p*p>n:break
        while n%p==0:
            n//=p;out.append(p)
    if n>1:out.append(n)
    return out

def sigma(n):
    return sum({j for a in range(1,isqrt(n)+1) if n%a==0 for j in (a,n//a)})

def length(p):
    return (p+1).bit_length()-1

def is_mersenne(p):
    return p>=3 and (p & (p+1))==0 and prime(p)

def order(r):
    n=2%r;j=1
    while n!=1:
        n=n*2%r;j+=1
    return j

def bases(bound,H):
    return [p for j in range(2,(bound+1).bit_length()) if (p:=(1<<j)-1)<=bound
            and is_mersenne(p) and H%p]

def products(P):
    for k in range(1,len(P)+1):
        for row in combinations(P,k):
            yield prod(row),sum(length(p) for p in row)

def eligible(H,E):
    s=sigma(H);b=(s&-s).bit_length()-1;S=s>>b
    if E%4!=2:return set()
    m=E//2
    if m==S:
        assert s!=2*H  # Perfect resonance excluded from the finite controls.
        out=set()
        for J in {1,6}|{order(r) for r in set(factors(H))}:
            num=S*((1<<J)-1)
            if num%H:continue
            T=num//H
            Q=factors(T)
            if T<=1 or len(set(Q))!=len(Q) or any(H%p==0 or not is_mersenne(p) for p in Q):continue
            if b-1+sum(length(p) for p in Q)==J:out.add(T)
        return out
    P=set(bases(m,H))
    for r in range((m+S).bit_length()):
        n= S*(1<<r)-m
        assert n
        P.update(p for p in set(factors(n)) if H%p and is_mersenne(p))
    return {T for T,L in products(sorted(P)) if s*(1<<L)-2*H*T==E}

def direct(H,E):
    if E%4!=2:return set()
    s=sigma(H);b=(s&-s).bit_length()-1;S=s>>b;m=E//2
    if m==S:
        J=max({1,6}|{order(r) for r in set(factors(H))})
        bound=(1<<(J-b+1))-1
    else:
        bound=S*(S+m)
    return {T for T,L in products(bases(bound,H)) if s*(1<<L)-2*H*T==E}

hits=0
for H in (1,45,105,135,315,585,855,1155,1275):
    for E in range(1,601):
        x=eligible(H,E)
        assert x==direct(H,E),(H,E,x)
        for T in x:
            N=H*T
            assert sigma(N)==2*N+E
            sums=1
            for d in range(1,min(E,N-1)+1,2):
                if N%d==0:sums|=sums<<d
            assert (sums>>E)&1, ('CHECK WEIRD',H,T,E,N)
            hits+=1
print('Menu and direct products agree throughout 5400 control cells; literal sigma and semiperfection checked for',hits,'hits.')
for H,T,E in ((1275,7,6),(135,7,30),(585,7,546)):
    assert T in eligible(H,E)
    print('H',H,'tail',T,'E',E,'N',H*T)
