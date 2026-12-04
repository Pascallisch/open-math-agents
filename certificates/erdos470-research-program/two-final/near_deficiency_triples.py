"""Search h*p*q*r at excess 2 through a bounded deficiency of the prefix h*p*q."""
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import hashlib,json,random,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from two_free_primes import ROOT,seeds_from_groups,greedy

def sum_floor(n,m,a,b):
    ans=0
    while True:
        if a>=m:
            t,a=divmod(a,m);ans+=n*(n-1)//2*t
        if b>=m:
            t,b=divmod(b,m);ans+=n*t
        y=a*n+b
        if y<m:return ans
        n,b=divmod(y,m);m,a=a,m

def compatible(low,high,a,m,W):
    """Count low≤T≤high with 1≤a*T mod m≤W."""
    if high<low:return 0
    n=high-low+1;b=(a*low)%m
    # Difference of floor sums counts residues in the positive target interval.
    return sum_floor(n,m,a,b+m-1)-sum_floor(n,m,a,b+m-W-1)

def scan(h,s,W,limit,stats,declared=None):
    d=2*h-s;m=s//2
    assert 0<W<m and d>0 and gcd(h,s)==1
    L=max(3,s//d+1);U=(s+isqrt(s*s+d*(s+2*W)))//d
    if U<L:return [],[]
    lower=L*(L+1)
    def cap(p):return p*(s*(p+1)+2*W)//(d*p-s)
    upper=max(cap(L),cap(U))
    a=h%m
    count=compatible(lower,upper,a,m,W)
    stats['rectangles']+=1;stats['max_compatible']=max(stats['max_compatible'],count)
    if count>limit:return [],[(lower,upper,count)]
    stats['compatible_products']+=count
    found=[]
    def test(T):
        w=(h*T)%m
        stats['direct_product_visits']+=1
        y,rem=divmod(d*T-2*w,s);y-=1
        if rem or y<0 or y*y<4*T:return
        delta=isqrt(y*y-4*T)
        if delta*delta!=y*y-4*T or (y-delta)%2:return
        p,q=(y-delta)//2,(y+delta)//2
        if not L<=p<q or p>U:return
        assert 2*h*T-s*(p+1)*(q+1)==2*w
        if gcd(T,h)>1 or p%2==0 or q%2==0 or not sp.isprime(p) or not sp.isprime(q):return
        n=h*T;r,rem=divmod(n-1,w);r-=1
        found.append((p,q,w,r if not rem else None))
        if not rem and r>2 and r%2 and n%r and sp.isprime(r):
            assert s*(p+1)*(q+1)*(r+1)==2*n*r+2
            if declared is not None:
                rec=dict(N=n*r,sigma=2*n*r+2,seed=declared,terminal=[p,q,r],prefix_deficiency=2*w)
                (ROOT/'ALERT-NEAR-DEFICIENCY-TRIPLE.json').write_text(json.dumps(rec));raise RuntimeError(rec)
    def visit(l,u,c):
        if not c:return
        if u-l<12:
            for T in range(l,u+1):
                if 1<=a*T%m<=W:test(T)
            return
        if c==u-l+1:
            for T in range(l,u+1):test(T)
            return
        mid=(l+u)//2
        c0=compatible(l,mid,a,m,W)
        visit(l,mid,c0);visit(mid+1,u,c-c0)
    visit(lower,upper,count)
    return found,[]
def control():
    rng=random.Random(470)
    for _ in range(500):
        m=rng.randrange(3,400);a=rng.randrange(1,m);w=rng.randrange(1,m);l=rng.randrange(0,800);u=rng.randrange(l,l+700)
        assert compatible(l,u,a,m,w)==sum(1<=a*x%m<=w for x in range(l,u+1))
    p,q,w=23,29,17;T=p*q;A=(p+1)*(q+1)//2;v=-w*pow(A,-1,T)%T
    for j in range(1,100000):
        s=v+j*T;h=(A*s+w)//T;r=(h*T-1)//w-1
        if s%2==0 and gcd(h,s*T)==1 and (h*T-1)%w==0 and sp.isprime(r) and gcd(h*T,r)==1:break
    else:raise AssertionError()
    st=Counter();hits,todo=scan(h,s,w,100000,st)
    assert not todo and (p,q,w,r) in hits
    return dict(h=h,s=s,w=w,p=p,q=q,r=r,counts=st)
def main():
    W,limit=map(int,sys.argv[1:]);st=Counter();samples=[];unsearched=[];digest=hashlib.sha256();top={}
    def test(f,h,s,unused):
        if h.bit_length()<140 or s//2<=W:return
        st['selected_prefixes']+=1
        hits,pending=scan(h,s,W,limit,st,f)
        if pending:unsearched.append(dict(factors=f,rectangles=pending))
        for z in hits:
            st['prime_pair_deficiencies']+=1
            if z[-1] is not None:st['integral_last_primes_to_test']+=1
            if len(samples)<20:samples.append(dict(seed=f,completion=z))
        digest.update(str(h).encode()+b'\n')
    seen=seeds_from_groups(st,top,test);greedy(100000,128,st,top,seen,test)
    rec=dict(max_half_deficiency=W,product_limit=limit,core_min_bits=140,counts=st,control=control(),unsearched=unsearched,examples=samples,digest=digest.hexdigest())
    out=ROOT/f'near-deficiency-triples-{W}-{limit}.json';out.write_text(json.dumps(rec));print(out.name,st,'unfinished',len(unsearched),flush=True)
if __name__=='__main__':main()
