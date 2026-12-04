"""E=14 direct construction using a fresh cube and even prime-power blocks."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd,prod,isqrt
from pathlib import Path
import json,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.append(str(Path(__file__).resolve().parent.parent / 'mixed-pairs'))
from equal_power_pair import complete_power
from product_completion import integer_cap
from jacobi22 import jacobi

@lru_cache(maxsize=40000)
def factors(n):
    return tuple(map(int,sp.factorint(n)))

def core(a,b,r):
    if not(a%2 and b%6==4 and r%24==19 and sp.isprime(r)):return None
    h=3**a*7**b*r**3
    blocks=[(3**(a+1)-1)//2,(7**(b+1)-1)//6,r+1,r*r+1]
    s=prod(blocks);K=3*r
    if s>=2*h or 14%gcd(h,s) or s%49==0:return None
    two=s&-s
    if not any((K*z*z+7)%two==two//2 for z in range(1,two,2)):return None
    for v in blocks:
        for q in factors(v):
            if q not in (2,7) and pow(-7*K,(q-1)//2,q)!=1:return None
    return h,s,K,blocks

def test(a,b,r,k,cap):
    seed=core(a,b,r);assert seed
    H,S,K,parts0=seed;st=Counter();todo=[];hits=[]
    small_inert=prod(q for q in sp.primerange(13,400) if q%3==1 and jacobi(-7*K,int(q))<0)
    @lru_cache(maxsize=30000)
    def okay(v):
        if v%7==0:v//=7
        return jacobi(-7*K,v)==1 and gcd(v,small_inert)==1
    def visit(h,s,left,tail,blocks):
        if s>=2*h:return
        lo=tail[-1]+1 if tail else 15
        if left==2:
            for p,q in complete_power(h,s,14,lo-1,2,parts0+blocks,st):
                if gcd(p*q,h)==1 and sp.isprime(p) and sp.isprime(q):
                    n=h*(p*q)**2;sig=s*(p*p+p+1)*(q*q+q+1)
                    assert sig==2*n+14
                    rec=dict(N=n,sigma=sig,seed=[a,b,r],squares=tail+[p,q])
                    Path(__file__).with_name('ALERT-FOURTEEN-CUBE.json').write_text(json.dumps(rec))
                    raise RuntimeError(rec)
                hits.append([tail,p,q])
            return
        hi=integer_cap(h,s,left)
        if hi>cap:todo.append([tail,left,max(cap+1,lo),hi])
        for p in sp.primerange(lo,min(hi,cap)+1):
            if p%3!=2 or h%p==0 or s%p==0:continue
            v=p*p+p+1
            if 14%gcd(v,h) or s*v%49==0 or not okay(v):continue
            st['prefixes']+=1
            visit(h*p*p,s*v,left-1,tail+[int(p)],blocks+[v])
    visit(H,S,k,[],[])
    return dict(r=r,h=H,sigma=S,kernel=K,counts=st,unsearched=todo,composite_hits=hits)

def main():
    a,b,k,upper,take=map(int,sys.argv[1:]);rows=[]
    for r in range(19,upper+1,24):
        seed=core(a,b,r)
        if seed:
            if k:rows.append(test(a,b,r,k,1000000))
            else:rows.append(dict(r=r,h=seed[0],sigma=seed[1],kernel=seed[2]))
        if take and len(rows)>=take:break
    out=Path(__file__).with_name(f'fourteen-cubes-{a}-{b}-{k}-{upper}-{take}.json')
    out.write_text(json.dumps(dict(a=a,b=b,square_rank=k,prime_range=[19,upper],take=take,rows=rows)))
    print(out.name,'cores',len(rows),'first',[z['r'] for z in rows[:6]],'pending',sum(len(z.get('unsearched',[])) for z in rows),flush=True)

if __name__=='__main__':main()
