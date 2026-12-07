"""Director reconstruction from Thing 2's two signed inputs and explicit coins."""
from itertools import combinations
from math import gcd

def divisors(n):
    return [a for a in range(1,n+1) if n%a==0]

for N,K,x,y,E,fiber,expect,coins in [
    (3465,9,5,7,558,(9,9),5,(45,21,63,105,315,9)),
    (8085,49,3,11,246,(56,1),7,(147,77,15,7)),
]:
    ds=divisors(K)
    bank={sum(c) for i in range(len(ds)+1) for c in combinations(ds,i)}
    assert E==sum(divisors(N))-2*N
    assert all(sum(divisors(N//r))<2*(N//r) for r in divisors(N) if len(divisors(r))==2)
    assert not any(x*a+y*b+55*k+u==E for a in bank-{0} for b in bank-{0}
                   for k in bank-{0} for u in bank)
    hull={}
    for a in bank-{0}:
        for k in bank-{0}:
            slots={b for b in range(1,max(bank)+1) if 0<=E-x*a-55*k-y*b<=max(bank)}
            if slots: hull[a,k]=slots
    assert len(hull)==expect
    a,k=fiber; slots=hull[fiber]
    left=slots & bank
    right={b for b in slots if E-x*a-55*k-y*b in bank}
    assert left and right and left.isdisjoint(right) and left|right==slots
    assert len(coins)==len(set(coins)) and sum(coins)==E and all(d<N and N%d==0 for d in coins)
    print(N,'true excess',E,'nonempty hulls',len(hull),'all miss for reserve 55',
          'disjoint slots',sorted(left),sorted(right),'repair',coins)
