"""Two arbitrary terminal primes at excess two on actual squarefree odd prefixes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import hashlib,json,sys
import sympy as sp

ROOT=Path(__file__).resolve().parent

def completions(h,s,stats,E=2,after=2):
    d=2*h-s
    assert d>0 and s%2==0 and E%2==0 and gcd(h,s)==1
    # A proper nondeficient prefix cannot finish at E=2 for these inputs.
    L=max(3,after+1,s//d+1)
    U=(s+isqrt(2*h*s))//d
    if U<L:return []
    def cap(p):return p*(s*(p+1)-E)//(d*p-s)
    m=s//2
    residue=-(E//2)*pow(h,-1,m)%m
    def interval(first):
        if first>U:return 0,-1,0
        lower=first*(first+1);upper=max(cap(first),cap(U))
        count=max(0,(upper-(lower+(residue-lower)%m))//m+1)
        return lower,upper,count
    lower,upper,count=interval(L)
    stats['initial_max_product_classes']=max(stats['initial_max_product_classes'],count)
    pairs=[];best=0
    if count>10000:
        # Directly test a short block of p nearest the pole, where its product
        # envelope is widest. On the remaining interval the CRT cap contracts.
        cost=4*count;J=1
        while J<=U-L+1 and J//2<cost:
            _,_,rem=interval(L+J)
            candidate=(J+1)//2+4*rem
            if candidate<cost:cost=candidate;best=J
            J*=2
        for p in range(L+(L%2==0),L+best,2):
            q,rem=divmod(s*(p+1)-E,d*p-s)
            if not rem and q>p:pairs.append((p,q))
        stats['direct_pole_bases']+=(best+1)//2
        L+=best;lower,upper,count=interval(L)
    stats['max_product_classes']=max(stats['max_product_classes'],count)
    stats['max_penultimate_bits']=max(stats['max_penultimate_bits'],U.bit_length())
    stats['max_product_bits']=max(stats['max_product_bits'],max(0,upper).bit_length())
    for T in range(lower+(residue-lower)%m,upper+1,m):
        stats['product_tests']+=1
        val,r=divmod(d*T+E,s)
        if r:continue
        y=val-1
        if y<0 or y*y<4*T:continue
        z=isqrt(y*y-4*T)
        if z*z!=y*y-4*T or (y-z)%2:continue
        p,q=(y-z)//2,(y+z)//2
        if not L<=p<q or p>U:continue
        assert p*q==T and s*(p+1)*(q+1)==2*h*T+E
        pairs.append((p,q))
    return pairs

def check(f,h,s,st):
    if s>=2*h or gcd(h,s)>1:return
    st['prefixes']+=1;st['max_rank']=max(st['max_rank'],len(f));st['max_h_bits']=max(st['max_h_bits'],h.bit_length())
    for p,q in completions(h,s,st):
        if p%2 and q%2 and gcd(h,p*q)==1 and sp.isprime(p) and sp.isprime(q):
            rec=dict(N=h*p*q,sigma=s*(p+1)*(q+1),seed=f,terminal=[p,q],excess=2,
                     subset_certificate='The only positive odd integer at most 2 is 1; distinct proper divisors cannot sum to 2.')
            (ROOT/'ALERT-TWO-FREE-PRIMES.json').write_text(json.dumps(rec));raise RuntimeError(rec)
        st['composite_or_nonfresh_pairs']+=1

def control():
    # Synthetic fixed-excess arithmetic and a genuine multiplicative prefix at its own E.
    p,q=23,29
    # (p+1)(q+1)s−2pq h=2 has gcd=2. Choose a compatible even s and odd h.
    A=(p+1)*(q+1)//2;B=p*q;v=pow(A,-1,B)
    for u in range(1,100):
        s=v+B*u;h=(A*s-1)//B
        if s%2==0 and h%2 and gcd(h,s)==1 and s<2*h:break
    assert (p,q) in completions(h,s,Counter())
    # Use a true odd squarefree prefix with a terminal bound containing p and q.
    f=(3,7,19,31);H=prod(f);S=prod(t+1 for t in f)
    found=None
    for p in sp.primerange(3,100):
        for q in sp.primerange(p+1,200):
            if gcd(H,p*q)>1:continue
            e=S*(p+1)*(q+1)-2*H*p*q
            if 0<e and S*p<2*H*p and S*(p+1)<2*H*p:
                if (p,q) in completions(H,S,Counter(),e):
                    found=(H,S,p,q,e);break
        if found:break
    assert found
    return dict(fixed_excess=[h,s,23,29,2],actual=found)

def seeds_from_groups(st,top,visit=check):
    seen=set()
    src=json.loads((ROOT/'second-branch-29-967-4.json').read_text())
    add=json.loads((ROOT/'second-local-closure.json').read_text())
    pools=[z['forced'] for row in src for c in row['cases'] for z in c['unresolved']]
    pools.extend(c['result']['forced'] for row in add for c in row['rows'] if c['result']['status']=='viable')
    for f0 in pools:
        f=tuple(sorted(f0));h=prod(f);s=prod(t+1 for t in f)
        if h in seen or s>=2*h:continue
        seen.add(h);visit(f,h,s,st);top[h]=(s,f)
    return seen

def greedy(primecap,maxrank,st,top,seen,visit=check):
    primes=[int(q) for q in sp.primerange(3,primecap+1)]
    for smallest in (3,5,7,11,13,17):
        possible=[q for q in primes if q>smallest and (q+1)%smallest]
        masks=[()]+[(j,) for j in range(15)]+list(combinations(range(13),2))
        for mask in masks:
            h=smallest;s=smallest+1;f=[smallest]
            for i,p in enumerate(possible):
                if i in mask or s%p==0 or gcd(h,p+1)>1:continue
                hh=h*p;ss=s*(p+1)
                if ss>=2*hh:continue
                f.append(p);h,s=hh,ss
                if h not in seen:
                    visit(tuple(f),h,s,st);seen.add(h)
                    if len(f)>=5:top[h]=(s,tuple(f))
                if len(f)>=maxrank:break
    return seen

def main():
    cap,k=map(int,sys.argv[1:]);st=Counter();top={}
    rows=[]
    def record(f,h,s,t):
        rows.append((h,s));check(f,h,s,t)
    seen=seeds_from_groups(st,top,record);greedy(cap,k,st,top,seen,record)
    digest=hashlib.sha256()
    for h,s in sorted(rows):digest.update(f'{h} {s}\n'.encode())
    best=sorted(top,key=lambda h:F(2*h-top[h][0],h))[:35]
    rec=dict(primecap=cap,max_seed_rank=k,counts=st,control=control(),ordered_prefix_sha256=digest.hexdigest(),
             selected=[dict(H=h,sigma=top[h][0],factors=top[h][1]) for h in best])
    out=ROOT/f'two-free-primes-{cap}-{k}.json';out.write_text(json.dumps(rec))
    print(out.name,st,'best pole',2*best[0]//(2*best[0]-top[best[0]][0]),flush=True)
if __name__=='__main__':main()
