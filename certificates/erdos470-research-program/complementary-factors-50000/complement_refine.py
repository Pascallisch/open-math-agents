"""Bounded proof trees for the fourteen three-prime-base complementary factors."""
from pathlib import Path
from math import gcd,lcm,prod
from functools import lru_cache
from sympy import factorint
import json
from complement_check import divisors,sigma

@lru_cache(None)
def factors(n):
    return {int(p):int(e) for p,e in factorint(n).items()}

@lru_cache(None)
def certificate(q,core,cap=1000000):
    if gcd(q,core)!=1:return None
    target=2*core
    ds=sorted(d for d in divisors(factors(q)|factors(core)) if d<=target)
    D=set(ds)
    if any(target-x in D for x in ds if 2*x<target):
        x=next(x for x in ds if 2*x<target and target-x in D)
        return [x,target-x]
    if target>cap:return None
    bits=1;mask=(1<<(target+1))-1;history=[]
    for d in ds:
        history.append((bits,d));bits=(bits|bits<<d)&mask
        if bits>>target:
            ans=[];k=target
            for old,c in reversed(history):
                if not (old>>k)&1:ans.append(c);k-=c
            assert sum(ans)==target and len(set(ans))==len(ans) and all(core*q%x==0 for x in ans)
            return ans
    return None

def refine(row,maxdepth,maxcore):
    q,a,b=row['q'],row['A'],row['B']
    def walk(core,chosen):
        fixed_sigma=prod((p**(e+1)-1)//(p-1) for p,e in chosen.items())
        core=lcm(core,b*(fixed_sigma//gcd(fixed_sigma,a)))
        if core%2==0 or gcd(q,core)>1:return {'reason':'incompatible required divisor','core':core}
        if core>maxcore:return {'open':core}
        f=factors(core)
        for p,e in list(f.items()):
            if e%2 and (p+1)*(e+1)%(4*(a&-a))==0:
                core*=p;f=factors(core)
        if any(f.get(p,0)>e for p,e in chosen.items()):return {'reason':'conflicting exponent','core':core}
        if sigma(f)*b>a*core:return {'reason':'abundancy','core':core}
        hit=certificate(q,core)
        if hit:return {'reason':'subset','core':core,'terms':hit}
        if len(chosen)>=maxdepth or core>maxcore:return {'open':core}
        # Expose an obligatory prime to a finite exponent cutoff when all
        # higher exponents have one common obligatory-divisor certificate.
        for p in sorted(f):
            if p in chosen:continue
            tail=core
            for j in range(f[p]+1,f[p]+7):
                tail*=p
                if tail>maxcore:break
                omit=certificate(q,tail)
                over=sigma(factors(tail))*b>a*tail
                if omit or over:
                    kids=[walk(core*p**(e-f[p]),chosen|{p:e}) for e in range(f[p],j)]
                    return {'core':core,'split':p,'from':f[p],'tail_exponent':j,'tail_core':tail,'tail':omit or 'abundancy','children':kids}
        return {'open':core}
    return walk(b,{})

def opens(tree):
    if 'open' in tree:return 1
    return sum(map(opens,tree.get('children',[])))
if __name__=='__main__':
    base=Path(__file__).resolve().parent
    rows=json.loads((base/'complement-50k.json').read_text())['surviving_complements']
    out=[]
    for row in rows:
        if row['prime_bases']<3:continue
        tree=refine(row,6,10**14)
        out.append({'input':row,'tree':tree,'open_leaves':opens(tree)})
        print(row['q'],opens(tree),flush=True)
    (base/'complement-14-trees.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
