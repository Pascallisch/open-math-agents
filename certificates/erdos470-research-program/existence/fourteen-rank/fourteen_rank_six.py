"""Odd square-kernel-3 exact excess-14 search by arbitrary sorted primes and exponents."""
from collections import Counter
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import json,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jacobi22 import jacobi

E=14
inert=prod(q for q in sp.primerange(5,350) if q!=7 and pow(-21,(q-1)//2,q)==q-1)
@lru_cache(maxsize=50000)
def block(p,e):
    n=p**e
    return n,(p*n-1)//(p-1)
@lru_cache(maxsize=50000)
def local(p,e):
    z=block(p,e)[1]
    return z%3 and z%49 and gcd(z,inert)==1
def allowed(p,e,rad):
    return local(p,e) and E%gcd(rad,block(p,e)[1])==0

def axis(p,e,step,rad):
    while not allowed(p,e,rad):
        if not step:return None
        e+=step
    return (p,e,step)

def exact_character(p,e):
    v=block(p,e)[1]
    while not v%2:v//=2
    if not v%7:v//=7
    return jacobi(-21,v)==1

def evaluate(a,rank,early,limit):
    stat=Counter();pending=[];rad0=3
    def visit(box,rad,left):
        n=s=U=D=1;neg=0
        for p,e,step in box:
            z,v=block(p,e);n*=z;s*=v
            U*=p if step else v;D*=p-1 if step else z
            if p%3==1 and e%6==4:neg+=1
        stat['cells']+=1
        if s>=2*n:
            if not left and s-2*n==14:
                rec=dict(N=n,sigma=s,factors=[(p,e) for p,e,step in box])
                Path(__file__).with_name('ALERT-E14-SIX.json').write_text(json.dumps(rec));raise RuntimeError(rec)
            return
        if not left and U<=2*D:return
        def refine():
            i=min((i for i,(_,_,step) in enumerate(box) if step),key=lambda i:box[i][0]**(box[i][1]+1))
            p,e,step=box[i]
            stat['largest_split_exponent']=max(stat['largest_split_exponent'],e)
            if exact_character(p,e):visit(box[:i]+((p,e,0),)+box[i+1:],rad,left)
            visit(box[:i]+(axis(p,e+step,step,rad),)+box[i+1:],rad,left)
        if not left or U>=2*D:
            assert U!=2*D
            refine();return
        last=box[-1][0]
        if left==1:
            lo=max(last+1,2*n//(2*n-s));hi=2*D//(2*D-U)
            if hi-lo>8 and any(step for _,_,step in box):refine();return
            stat['max_final_base']=max(stat['max_final_base'],hi)
            if hi<lo:return
            bases=(p for p in range(lo+(lo%2==0),hi+1,2) if sp.isprime(p))
        else:
            lo=last+1;L=1;H=2*D*left//(2*D-U)+2
            while H-L>1:
                t=(L+H)//2
                if U*t**left>2*D*(t-1)**left:L=t
                else:H=t
            hi=L
            if hi>limit:
                pending.append(dict(box=box,left=left,interval=[max(lo,limit+1),hi]))
                hi=limit
            stat['max_early_base']=max(stat['max_early_base'],L)
            bases=sp.primerange(lo,hi+1)
        for prime in bases:
            p=int(prime)
            if p in (11,13) or (p==5 and a!=1):continue
            if len(box)==1 and early and p!=early:continue
            R=rad*p
            if p!=7 and any(not step and block(t,e)[1]%p==0 for t,e,step in box):continue
            if p==7:tracks=[(12,6)]
            elif p%3==2:tracks=[(2,2)]
            else:
                tracks=[(6,6)]
                if p>=37 and not(p%4==3 and p%7 not in (0,1,2,4)):
                    tracks.append((4,6))
            if left==1:
                tracks=[(e,step) for e,step in tracks if (neg+(p%3==1 and e%6==4))%2==1]
            if not tracks:continue
            old=tuple(axis(t,e,step,R) for t,e,step in box)
            assert all(x is not None for x in old)
            for e,step in tracks:
                child=axis(p,e,step,R)
                visit(old+(child,),R,left-1)
    seed=axis(3,a,0 if a==1 else 4,rad0)
    visit((seed,),rad0,rank-1)
    return dict(first_exponent=a,rank=rank,second_base=early,stats=stat,unsearched=pending)
if __name__=='__main__':
    a,rank,early,cap=map(int,sys.argv[1:])
    assert a in (1,25)
    result=evaluate(a,rank,early,cap)
    out=Path(__file__).with_name('fourteen-any-'+'-'.join(sys.argv[1:])+'.json')
    out.write_text(json.dumps(result));print(out.name,result['stats'],'pending',len(result['unsearched']),flush=True)
