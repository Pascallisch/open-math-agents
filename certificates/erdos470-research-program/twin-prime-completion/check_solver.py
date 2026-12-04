"""Compare the affine search against brute force on independently generated small systems."""
from itertools import product
from pathlib import Path
from random import Random
from subprocess import run
import sys
rng=Random(470)
cases=0
for n in (5,8,11,13):
    for repeat in range(8):
        planted=[rng.randrange(2) for i in range(n)]
        cost=[rng.randrange(1,12) for i in range(n)]
        budget=sum(cost[i]*z for i,z in enumerate(planted))+rng.randrange(5)
        rules=[]
        for owner in range(-1,n):
            for k in range(rng.randrange(3)):
                co=[rng.randrange(13) if rng.randrange(3) else 0 for i in range(n)]
                rhs=sum(x*y for x,y in zip(co,planted))%13
                if repeat%2 and rng.randrange(4)==0: rhs=(rhs+1)%13
                rules.append((owner,rhs,co))
        text=[f'{n} {max(1,budget)}']+[f'{100+i} {c}' for i,c in enumerate(cost)]
        text+=[' '.join(map(str,[owner,rhs,*co])) for owner,rhs,co in rules]
        out=run([sys.argv[1]],input='\n'.join(text)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
        actual={tuple(map(int,l.split()[1:])) for l in out if l.startswith('omitted')}
        expected=set()
        for ys in product(range(2),repeat=n):
            if sum(c*y for c,y in zip(cost,ys))>max(1,budget):continue
            if all((owner>=0 and ys[owner]) or sum(a*y for a,y in zip(co,ys))%13==rhs for owner,rhs,co in rules):
                expected.add(tuple(i+100 for i,y in enumerate(ys) if y))
        assert actual==expected
        cases+=1
print(cases,'complete brute-force comparisons passed')
