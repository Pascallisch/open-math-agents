"""Exact finite checks of the paired modular gates and multiplier minima."""
from collections import defaultdict


def geo(q,n,m):return sum(pow(q,j,m) for j in range(n))%m


classes=defaultdict(set)
for q in (1,13):
    for d in range(1,97,2):
        A=geo(q,d,8)
        B=(pow(q,d,16)+1)//2
        if A not in (1,3) or B not in (1,7):continue
        L=3*pow(A*B,-1,8)%8
        classes[q].add((d%8,L))
        assert (L*A*B)%8==3
assert dict(classes)=={1:{(1,3),(3,1)},13:{(1,5)}}
print('allowed (d mod 8, L mod 8)',{q:sorted(z) for q,z in classes.items()})
print('least positive multiples of 3 in the multiplier classes',
      [next(k for k in range(1,25) if not k%3 and k%8==r) for r in (3,1,5)])
assert [next(k for k in range(1,25) if k%3==2 and (b*k)%8==7) for b in (1,7)]==[23,17]
print('singleton predecessor minima',23,17)
assert ((pow(13,7,16)+1)//2)%8==3
print('q=13 length 7 fails the plus factor, even though the minus factor passes')
