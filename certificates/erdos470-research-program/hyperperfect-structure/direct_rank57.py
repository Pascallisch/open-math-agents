"""Enumerate all possible 56-prime predecessors with integer product bounds and exact division."""
from math import prod
from pathlib import Path
import runpy
base=runpy.run_path(str(Path(__file__).with_name('compulsory_support.py')))
pool,compatible,threshold=[base[k] for k in ('pool','compatible','threshold')]
assert not threshold(55,0,3*2825**2,2*2826**2)
legal=[]
for p in pool:
    if all(compatible(p,q) for q in legal):
        legal.append(p)
        if len(legal)==57:break
assert 2*prod(p+1 for p in legal)>3*prod(legal)
core=[p for p in legal if not threshold(57,p)]
assert len(core)==31 and sum(p<=max(core) for p in pool)<57
options=[p for p in pool if p<=2824 and p not in core and all(compatible(p,c) for c in core)]
assert len(options)==97
# For k unknown predecessors and the final bigger prime, bound the last two
# contributions by using the kth smallest available base twice.
blocks={}
for count in range(1,26):
    for start in range(len(options)-count+1):
        small=options[start:start+count]
        blocks[start,count]=(prod(p+1 for p in small)*(small[-1]+1),prod(small)*small[-1])
# In addition to exact products this implementation omits incompatible future
# primes at entry, and checks every leaf using the divisibility identity.
nodes=leaves=positive=integer=accepted=0
def visit(start, count, h, sigma, chosen):
    global nodes,leaves,positive,integer,accepted
    nodes+=1
    if not count:
        leaves+=1
        deficit=3*h-2*sigma
        if deficit<=0:return
        positive+=1
        last,rem=divmod(2*sigma-1,deficit)
        if rem:return
        integer+=1
        if last>max(chosen[-1],core[-1]):
            accepted+=1
            print('last-base alert',h,last,flush=True)
        return
    for i in range(start,len(options)-count+1):
        num,den=blocks[i,count]
        if 2*sigma*num<=3*h*den:break
        p=options[i]
        if any((p+1)%q==0 for q in chosen):continue
        visit(i+1,count-1,h*p,sigma*(p+1),chosen+[p])
visit(0,25,prod(core),prod(p+1 for p in core),[])
print('compulsory primes',core)
print('nodes',nodes,'leaves',leaves,'exact divisions',positive,'integral quotients',integer,'eligible terminal integers',accepted)
assert accepted==0
