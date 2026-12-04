"""Compare both billion-core sieves and certify omission coverage by one growing interval plus bounded bitsets."""
from collections import Counter
from math import gcd
from pathlib import Path
import json
from sympy import divisors,factorint,divisor_sigma,isprime
R=Path(__file__).resolve().parent
def run(ds):
    bits=1;total=0;j=0
    for j,d in enumerate(ds):
        if total+d>65536:break
        bits|=bits<<d;total+=d
    else:j=len(ds)
    runs=bin(bits)[2:][::-1].split('0')
    length=max(map(len,runs));lo=0
    for t in runs:
        if len(t)==length:break
        lo+=len(t)+1
    high=lo+length-1
    for d in ds[j:]:
        if d>high-lo+1:break
        high+=d
    return bits,total,lo,high
def parameters(h,s):
    d=2*h-s
    L=max((s//(d+1)+1)|1,3);U=(s-1)//d
    Q=s//d+1;non=None
    if isprime(Q) and h%Q and Q*s>2*h*(Q-1):
        a=0;E=-d
        while E<=0:E=Q*E+s;a+=1
        if E<Q and a>=2:non=(Q,a,E)
    return L,U,non
def main():
    src=R/'rough-single-all-1b.tsv';other=R/'check-rough-single-1b.tsv'
    a=[list(map(int,z.split())) for z in src.read_text().splitlines()];b=[list(map(int,z.split())) for z in other.read_text().splitlines()]
    assert len(a)==len(b);st=Counter();missing=[];pending=[];plants=[]
    for (h,s,p,low,high,Q,A,E),(h1,s1,ql,qu,Q1,A1,E1) in zip(a,b):
        d=2*h-s
        top=low+(high-low)//(2*d)*(2*d)
        assert (h,s,(s-top)//d,(s-low)//d,Q,A,E)==(h1,s1,ql,qu,Q1,A1,E1)
        assert sum(divisors(h))==s
        ds=list(map(int,divisors(h)));bits,cap,L,U=run(ds)
        st['against_independent_sieve']+=1
        # The gap below the certified interval and its right tail are the only points needing extra work.
        for left,right in [(low,min(top,L-1)),(max(low,U+1),top)]:
            x=low+max(0,(left-low+2*d-1)//(2*d))*(2*d)
            for e in range(x,right+1,2*d):
                q=(s-e)//d
                if e>cap:pending.append([h,e,q]);continue
                if bits>>e&1:st['small_bitset_pass']+=1
                else:
                    # e is below the candidate seed total. Check every actual divisor ≤e independently.
                    z=1
                    for v in ds:
                        if v>e:break
                        z|=z<<v
                    if not(z>>e&1):missing.append([h,e,q])
                    else:st['all_small_divisors_pass']+=1
    assert not pending and all(gcd(h,q)>1 or not isprime(q) for h,e,q in missing)
    # Six real even primitive weird controls; the locator and raw bitset return the actual weird gap.
    for n in (9272,73616,243892,338572,343876,682592):
        E=int(divisor_sigma(n))-2*n;h=1;q=0
        for p,e in factorint(n).items():
            if p<=E:h*=p**e
            else:assert q==0 and e==1;q=p
        s=int(divisor_sigma(h));ql,qu,_=parameters(h,s)
        assert ql<=q<=qu and s-(2*h-s)*q==E
        z=1
        for t in divisors(h):
            if t<=E:z|=z<<t
        assert z>>E&1==0;plants.append([h,q,E])
    symbolic=[]
    for q,a,k,e in [(17,3,1,6),(67,2,1,5),(73,5,1,6),(19,4,3,5)]:
        d=k*(q**a-1)//(q-1)-e
        if (d*q+k)%2:continue
        h=(d*q+k)//2;s=2*h-d
        assert parameters(h,s)[2]==(q,a,e)
        symbolic.append([h,s,q,a,e])
    assert len(symbolic)>=2
    out=dict(stats=st,missing=missing,pending=pending,even_positive_controls=plants,synthetic_nonlinear=symbolic)
    (R/'verify-rough-single-1b.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(dict(st),missing,len(plants),len(symbolic))
if __name__=='__main__':main()
