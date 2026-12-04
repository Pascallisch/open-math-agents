"""Exact integer upper bounds for whole intervals of the last two ray coefficients."""
from collections import Counter, deque
import argparse

def machine(a):
    assert a>1 and a%3
    upper=(a+1)//2
    digits=(0,1,a,a+1)
    single=[[] for _ in range(3)]
    for j in range(3):
        for c in range(upper+1):
            single[j].append(sum(1<<((c+d-j)//3) for d in digits if (c+d-j)%3==0))
    masks=[1]
    index={1:0}
    edges=[]
    for mask in masks:
        row=[]
        for j in range(3):
            nxt=0
            old=mask
            while old:
                bit=old&-old
                nxt|=single[j][bit.bit_length()-1]
                old-=bit
            if nxt not in index:
                index[nxt]=len(masks);masks.append(nxt)
            row.append(index[nxt])
        edges.append(row)
    incoming=[[] for _ in masks]
    for i,row in enumerate(edges):
        for k in row:incoming[k].append(i)
    unsafe={i for i,m in enumerate(masks) if m&1==0}
    todo=deque(unsafe)
    while todo:
        state=todo.popleft()
        for i in incoming[state]:
            if i not in unsafe:
                unsafe.add(i);todo.append(i)
    return masks,edges,unsafe

def uniform(a, limit):
    masks,edges,unsafe=machine(a)
    h=1
    while 2*3**h<3*limit:h+=1
    # Exactly 3^t length-t words give 0 through 3^t−1. For n=3^t,
    # discard y=0 or count the upper endpoint as one possibly missing word.
    distribution=Counter({0:1}) if 0 in unsafe else Counter()
    t=0
    while True:
        unfinished=sum(distribution.values())
        if t>h and (unfinished+1)*3**h<3**t:
            return len(masks),len(unsafe),h,t,unfinished
        new=Counter()
        for i,count in distribution.items():
            for j in edges[i]:
                if j in unsafe:new[j]+=count
        distribution=new
        t+=1
        if t>2000:raise RuntimeError('no certificate within this computational run')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('a',type=int);p.add_argument('limits',type=int,nargs='+');args=p.parse_args()
    for bound in args.limits:
        states,unsafe,h,t,unresolved=uniform(args.a,bound)
        print('a',args.a,'b+c at most',bound,'states',states,'unsafe',unsafe,'h',h,'all bands t >=',t,'unresolved words at this band',unresolved,flush=True)
