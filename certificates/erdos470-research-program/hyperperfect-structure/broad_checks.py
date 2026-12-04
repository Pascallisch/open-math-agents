"""Exhaustively compare the subset gap formula and scaled row folds on finite controls."""
from itertools import combinations_with_replacement
from math import gcd

def sums(coins):
    x=1
    for c in coins:x |= x<<c
    return x

def predicted(coins):
    previous=0;gap=0
    for c in sorted(coins):
        gap=max(gap,c-previous);previous+=c
    return gap

count=0
for n in range(1,7):
    for coins in combinations_with_replacement(range(1,11),n):
        bits=sums(coins)
        points=[i for i in range(sum(coins)+1) if (bits>>i)&1]
        assert max(b-a for a,b in zip(points,points[1:]))==predicted(coins)
        count+=1
rows=0
for h in [25,35,45,63,75,81,105,135]:
    for cutoff in range(3,h):
        small=[d for d in range(2,cutoff+1) if h%d==0]
        if not small:continue
        delta=predicted(small)
        for a in [3,5,7,11,15,21,25,33,35,45]:
            if gcd(h,a)>1:continue
            scale=[j for j in range(1,a+1) if a%j==0]
            p=max(j for j in scale if j>1 and all(j%d for d in range(2,j)))
            if sum(small)<p*delta:continue
            W=delta-1; bits=(1<<(W+1))-1
            for j in scale:
                for d in small: bits |= bits<<(j*d)
                W+=j*sum(small)
                assert bits==(1<<(W+1))-1
            rows+=1
print('multisets checked against direct subset enumeration',count)
print('truncated unitary-cofactor systems checked by inserting each individual coin',rows)
