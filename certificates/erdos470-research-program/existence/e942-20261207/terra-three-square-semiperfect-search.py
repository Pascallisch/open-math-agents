from math import prod
from bisect import bisect_right
factors=[(3,2),(5,1),(7,1),(317,4),(631,1),(1319,2),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(163417,1),(17751121,1),(10000000000000079,2),(100000000000000019,2),(1000000000000000079,2),(359683477262617,1)]
N=prod(p**e for p,e in factors); SIG=prod(sum(p**j for j in range(e+1)) for p,e in factors);E=SIG-2*N
assert E>0
left=[];right=[];lc=rc=1
for p,e in sorted(factors,key=lambda z:z[1],reverse=True):
    if lc<=rc:left.append((p,e));lc*=e+1
    else:right.append((p,e));rc*=e+1

def divs(fs,limit=None):
    d=[1]
    for p,e in fs:
        d=[x*p**j for x in d for j in range(e+1) if limit is None or x*p**j<=limit]
    return sorted(d)
L=divs(left);R=divs(right)
seed=divs(factors,100000)
assert len(seed)==105
bits=1; history=[bits]
for v in seed:
    bits|=bits<<v;history.append(bits)
low=1266; high=sum(seed)-1266
mask=(1<<(high-low+1))-1
assert ((bits>>low)&mask)==mask
used=set(seed); chain=[];steps=0
while high<E:
    limit=high-low+1; best=0
    for a in L:
        if a>limit:break
        i=bisect_right(R,limit//a)-1
        while i>=0:
            z=a*R[i]
            if z not in used:
                if z>best:best=z
                break
            i-=1
    if best==0:
        print('STUCK steps',steps,'high',high,'remaining_digits',len(str(E-high)))
        break
    assert N%best==0 and best<N and best<=limit
    chain.append(best);used.add(best);high+=best;steps+=1
    if steps>2000:raise RuntimeError('unexpectedly long')
else:
    goal=E;chosen=[]
    for v in reversed(chain):
        prev=high-v
        if goal>prev:goal-=v;chosen.append(v)
        high=prev
    assert low<=goal<=high
    for i in range(len(seed)-1,-1,-1):
        if (history[i]>>goal)&1:continue
        v=seed[i];assert goal>=v and (history[i]>>(goal-v))&1
        chosen.append(v);goal-=v
    assert goal==0 and len(chosen)==len(set(chosen)) and sum(chosen)==E
    assert all(v<N and N%v==0 for v in chosen)
    print('CERTIFIED N',N,'sigma',SIG,'E',E,'chain_steps',steps,'chosen',len(chosen),'meet_lists',len(L),len(R))
    print('DIVISORS')
    for v in sorted(chosen):print(v)
