"""Produce positive extension certificates, alongside explicitly unresolved branches."""
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
import argparse
import json

@lru_cache(None)
def factors(n):
    from sympy import factorint
    return tuple((int(p),int(e)) for p,e in factorint(n).items())

@lru_cache(None)
def sigma(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factors(n))

@lru_cache(None)
def divisors(n):
    ds=[1]
    for p,e in factors(n):
        ds=[u*p**j for u in ds for j in range(e+1)]
    return tuple(sorted(ds))

def v2(x):
    return (x&-x).bit_length()-1

def small_subset(ds,t):
    if t==0:return []
    if t in ds:return [t]
    avail=set(ds)
    for a in ds:
        if 2*a>=t:break
        if t-a in avail:return [a,t-a]
    for j,x in enumerate(ds):
        if 3*x>=t:break
        for i in range(j+1,len(ds)):
            y=ds[i]
            if 2*y>=t-x:break
            if t-x-y in avail:return [x,y,t-x-y]
    return None

def bit_find(ds,remaining,cap):
    targets=[(t,ys) for t,ys in remaining if t<=cap]
    if not targets:return None
    m=max(t for t,_ in targets)
    bits=1;mask=(1<<(m+1))-1
    partial=[]
    length=16
    for i,x in enumerate(ds):
        if x>m:break
        if i%length==0:partial.append(bits)
        bits|=(bits<<x)&mask
        for t,ys in targets:
            if bits.bit_length()<=t or not ((bits>>t)&1):continue
            ans=[];v=t
            for start in range((i//length)*length,-1,-length):
                cur=partial[start//length]
                history=[]
                for coin in ds[start:min(start+length,i+1)]:
                    history.append((coin,cur));cur|=cur<<coin & mask
                for coin,old in reversed(history):
                    if (old>>v)&1:continue
                    ans.append(coin);v-=coin
            assert v==0
            return ys,ans
    return None

@lru_cache(maxsize=16384)
def layers(q,a,b,c,cap):
    assert c%b==0
    excess=a*(c//b)-sigma(c)
    if excess<0:return {'reason':'abundancy','core':c}
    t0=2*c
    maxb=t0//excess if excess else 0
    digits={0:()}
    for x in divisors(q):
        if x>maxb:break
        for s,ds in list(digits.items()):
            if s+x<=maxb and s+x not in digits:digits[s+x]=ds+(x,)
    cd=tuple(x for x in divisors(c*q) if x<=t0)
    targets=sorted([(t0-val*excess,ys) for val,ys in digits.items()])
    for t,ys in targets:
        zs=small_subset(cd,t)
        if zs is not None:return {'core':c,'reason':'layers','qterms':ys,'coreterms':zs}
    res=bit_find(cd,targets,cap)
    if res is not None:
        ys,zs=res
        return {'core':c,'reason':'layers','qterms':ys,'coreterms':zs}
    return None

def tree(q,a,b,depth,bound,cap):
    def visit(prev,known):
        S=prod((p**(e+1)-1)//(p-1) for p,e in known.items())
        c=lcm(prev,b*(S//gcd(S,a)))
        if c%2==0 or gcd(q,c)>1:return {'core':c,'reason':'denominator'}
        if c>bound:return {'open':c}
        for p,e in factors(c):
            if e%2 and v2(p+1)+v2(e+1)-1>v2(a):c*=p
        if any(c%p**(e+1)==0 for p,e in known.items()):return {'core':c,'reason':'exponent'}
        if c>bound:return {'open':c}
        result=layers(q,a,b,c,cap)
        if result:return result
        if len(known)>=depth:return {'open':c}
        for p,e in factors(c):
            if p in known:continue
            tail=c
            for f in range(e+1,e+7):
                tail*=p
                if tail>bound:break
                cert=layers(q,a,b,tail,cap)
                if cert is None:continue
                return {'core':c,'split':p,'from':e,'tail_exponent':f,'tail':cert,
                        'children':[visit(c*p**(i-e),known|{p:i}) for i in range(e,f)]}
        return {'open':c}
    return visit(b,{})

def opens(t):
    if 'open' in t:return 1
    return sum(opens(s) for s in t.get('children',[]))
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('rows',type=Path);cli.add_argument('output',type=Path)
    cli.add_argument('--depth',type=int,default=3);cli.add_argument('--bound',type=int,default=10**10)
    cli.add_argument('--cap',type=int,default=1200000)
    opt=cli.parse_args()
    rows=json.loads(opt.rows.read_text())['surviving_complements']
    out={}
    for r in rows:
        q=r['q']
        if r['prime_bases']!=2:continue
        out[q]=tree(q,r['A'],r['B'],opt.depth,opt.bound,opt.cap)
    opt.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('inputs',len(out),'closed',sum(opens(t)==0 for t in out.values()),'open Q',[q for q,t in out.items() if opens(t)][:40])
