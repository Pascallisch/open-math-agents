"""Exact, standard-library modular compatibility of sole-3 starter masks."""
from collections import defaultdict
from functools import lru_cache,reduce
from math import gcd,isqrt
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'hundredninetyninth/sole3-small-support-masks.json').read_text())
palette=data['palette']
M=data['remaining_deficient_masks']
L=720
ROW=L//8
assert L%8==0 and len(M)==1990 and palette[0]==3
assert all(mask&1 for mask in M)
FULL=(1<<(L*L))-1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def smooth(x):
    for q in (2,3):
        while x%q==0:x//=q
    return x==1

bad=tuple(p for p in range(5,L+2) if L%(p-1)==0 and prime(p) and not smooth(p+1))
assert not set(bad)&set(palette)

@lru_cache(None)
def row_tables(p):
    h=(p-1)//gcd(p-1,L)
    pow3=defaultdict(int)
    for j in range(L): pow3[pow(3,h*j,p)]|=1<<j
    B={v:row.to_bytes(ROW,'little') for v,row in pow3.items()}
    inverse=[pow(pow(2,h*i,p),-1,p) for i in range(L)]
    return h,inverse,B

@lru_cache(None)
def cells(p,c):
    h,inverse,B=row_tables(p)
    zero=bytes(ROW)
    return int.from_bytes(b''.join(B.get(c*u%p,zero) for u in inverse),'little')

def congruence(p,d):
    h,*_=row_tables(p)
    return cells(p,pow(d%p,h,p))

def compatible(d, masks=M):
    surviving=FULL
    for p in bad: surviving&=~congruence(p,d)
    common=reduce(int.__and__,masks)
    allowed=reduce(int.__or__,masks)
    for idx,p in enumerate(palette):
        if p==3:continue
        if common>>idx&1:surviving&=congruence(p,d)
        elif not allowed>>idx&1 and L%(p-1)==0:surviving&=~congruence(p,d)
        if not surviving:return []
    present={}
    for idx,p in enumerate(palette):
        if p==3:continue
        C=congruence(p,d)
        present[idx]=(C, bool(L%(p-1)==0))
    # Most constraining choices first. Enforcing absent primes requires
    # exact equality and is therefore only done when p−1 divides L.
    result=[]
    for mask in M:
        con=surviving
        for j,(inp,exact) in present.items():
            if mask>>j&1:con&=inp
            elif exact:con&=~inp
            if not con:break
        if con:result.append(mask)
    return result

if __name__=='__main__':
    print('L',L,'non-palette primes',bad)
    closed=[]
    for d in range(-71,72):
        if d%6 not in (1,5):continue
        r=compatible(d)
        print(d,len(r), 'compatible masks; without 5:',sum(not x&2 for x in r))
        if not r:closed.append(d)
    print('closed normalized signed shifts:',closed)
    assert not compatible(-7)
