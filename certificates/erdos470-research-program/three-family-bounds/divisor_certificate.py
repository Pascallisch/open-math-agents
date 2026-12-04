"""Construct the exact sum for the three divisor families near a power of three."""
from math import gcd
import argparse

def cantor(k):
    out=[0]
    for i in range(k):out += [x+3**i for x in out]
    return out

def correction(residue,B,k,plus):
    M=B+1 if plus else B-1
    if plus:
        if residue==M//2:return None
        n=residue if 2*residue<M else residue-M
    else:n=residue
    lo=hi=0
    for i in range(k):
        d=n%3
        if plus:
            if d==2:d=-1
            if d==1:lo+=3**i
            if d==-1:hi+=3**i
        else:
            if d>=1:lo+=3**i
            if d==2:hi+=3**i
        n=(n-d)//3
    assert n==0
    value=lo+B*hi
    assert value%M==residue
    return value or (B*B-1)//2

def represent(k,plus,b,target):
    B=3**k;M=B+1 if plus else B-1;a=B+2 if plus else B-2
    assert k>=1 and a>1 and b>1 and b%2 and b%3 and b!=a
    assert target>=b*((B*B-1)//2)
    good=set(cantor(k));g=gcd(b,M);mod=M//g
    y=None
    for r in sorted(good):
        if (target-r)%g:continue
        base=((target-r)//g*pow(b//g,-1,mod))%mod if mod>1 else 0
        for residue in range(base,M,mod):
            y=correction(residue,B,k,plus)
            if y is not None:break
        if y is not None:break
    if y is None:return None
    coins=[]
    i=0;z=y
    while z:
        z,d=divmod(z,3)
        assert d in (0,1)
        if d:coins.append(b*3**i)
        i+=1
    n=target-b*y
    assert n>=0 and n%M in good
    scale=1
    while n:
        options=[(d,(n-d)//3) for d in (0,1,a,a+1) if d<=n and (n-d)%3==0 and ((n-d)//3)%M in good]
        assert options,(a,n)
        d,n=options[0]
        if d in (1,a+1):coins.append(scale)
        if d in (a,a+1):coins.append(a*scale)
        scale*=3
    assert len(coins)==len(set(coins)) and sum(coins)==target
    ceiling=1
    while ceiling<target:ceiling*=3
    for r in (1,a,b):assert r*ceiling not in coins
    return coins

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('k',type=int);p.add_argument('sign',choices=['+','-']);p.add_argument('b',type=int);p.add_argument('target',type=int)
    args=p.parse_args()
    coins=represent(args.k,args.sign=='+',args.b,args.target)
    print(' '.join(map(str,sorted(coins))) if coins is not None else 'Outside the certified residue classes')
