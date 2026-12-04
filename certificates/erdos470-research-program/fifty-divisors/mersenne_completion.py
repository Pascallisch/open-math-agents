"""Enumerate all Mersenne completions, with an additional unbounded nonlinear block."""
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt
from pathlib import Path
import argparse,json
root=Path(__file__).resolve().parent

@lru_cache(None)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

@lru_cache(None)
def mersenne(j):
    if not prime(j):return False
    if j==2:return True
    m=(1<<j)-1;s=4
    for _ in range(j-2):s=(s*s-2)%m
    return s==0

def primepowers(p,xmax):
    x=p
    while x<=xmax:
        yield x
        x*=p

def nextpower(p,xlo):
    x=p
    while x<xlo:x*=p
    return x

def ceildiv(a,b):return -(-a//b)
def lower_product(coef,const,lo,hi):
    """Restrict to coef*x >= const, x in [lo,hi], with no upper end if hi is None."""
    if coef>0:lo=max(lo,ceildiv(const,coef))
    elif coef<0:hi=const//coef if hi is None else min(hi,const//coef)
    elif const>0:return 1,0
    return lo,hi

def search(h,s,p,target=2,alert=True,jmin=3,amin=1):
    assert h%2 and p%2 and gcd(h,p)==1 and target>0 and target<2*h*p**amin
    st=Counter();hits=[];unresolved=[]
    def hit(n,js,x):
        rec=dict(h=h,s=s,p=p,x=str(x),mersenne_exponents=js,n=str(n),target=str(target))
        hits.append(rec)
        if alert:
            from sympy import factorint,divisor_sigma,divisors
            factors={str(r):a for r,a in factorint(n).items()}
            assert int(divisor_sigma(n))==2*n+target and n%2==1
            small=[int(d) for d in divisors(n) if d<n and d<=target];bits=1
            for d in small:bits|=bits<<d
            if (bits>>target)&1:return
            rec.update(factors=factors,sigma=str(2*n+target),small_proper_divisors=small,subset_bits_through_target=hex(bits% (1<<(target+1))))
            (root/'ALERT-mersenne-completion.json').write_text(json.dumps(rec)+'\n')
            raise RuntimeError(str(rec))
    def fixed(H,S,x,j0,js):
        while True:
            st['fixed_prefixes']+=1
            d=2*H-S
            if d==-target:hit(H,js,x)
            if d<=0:return
            lo=ceildiv(2*H-target,d)
            # A nonfinal abundant/perfect prefix would add at least 2H to its excess.
            upper=(8*H-1)//(3*d)
            j=max(j0,(max(lo,1)-1).bit_length(),3)
            j+=1-j%2
            opts=[]
            while j<=upper.bit_length()-1:
                st['fixed_trials']+=1
                if j>4096:unresolved.append(('j',H,j));return
                q=(1<<j)-1
                if mersenne(j) and H%q:opts.append((j,q))
                j+=2
            if not opts:return
            if len(opts)>1:
                for j,q in opts:fixed(H*q,S*(q+1),x,j+2,js+[j])
                return
            j,q=opts[0];H*=q;S*=q+1;j0=j+2;js=js+[j]
            if len(js)>90:unresolved.append(('depth',H,j));return
    def axis(H,S,lo,hi,j0,js):
        st['axis_prefixes']+=1
        if len(js)>90:unresolved.append(('depth',H,j0));return
        g=p-1;C=2*H*g-p*S
        assert C and H%p
        if C<0:
            outer=(S+target*g)//(-C)
            if hi is not None:outer=min(hi,outer)
            for x in primepowers(p,outer):
                if x>=lo:fixed(H*x,S*((p*x-1)//g),x,j0,js)
            return
        # C>0 makes the current full prefix deficient at every free exponent.
        zmax=(8*H*g-1)//(3*C)
        zmin=ceildiv((2*H*lo-target)*g,C*lo+S)
        j=max(j0,(max(1,zmin)-1).bit_length(),3)
        j+=1-j%2
        while j<=zmax.bit_length()-1:
            st['axis_trials']+=1
            if j>4096:unresolved.append(('j',H,j));return
            z=1<<j;q=z-1
            if mersenne(j) and q!=p and H%q:
                L,U=lower_product(z*C-2*H*g,-z*S-target*g,lo,hi)
                L,U=lower_product(8*H*g-3*z*C,3*z*S+1,L,U)
                L=nextpower(p,L)
                if U is None or L<=U:
                    axis(H*q,S*z,L,U,j+2,js+[j])
            j+=2
    axis(h,s,p**amin,None,jmin,[])
    return st,hits,unresolved

def factortables(n):
    sp=list(range(n+1));sig=[1]*(n+1)
    for r in range(2,isqrt(n)+1):
        if sp[r]==r:
            for x in range(r*r,n+1,r):
                if sp[x]==x:sp[x]=r
    for h in range(2,n+1):
        r=sp[h];u=h;t=1
        while u%r==0:u//=r;t=r*t+1
        sig[h]=sig[u]*t
    return sp,sig
def plants(sp,sig):
    plants=[]
    for stamps in [[3],[3,5],[3,5,7],[5,7]]:
        mult=1;sm=1
        for j in stamps:mult*=(1<<j)-1;sm*=1<<j
        for h in range(3,len(sp),2):
            if gcd(h,mult)>1:continue
            n=h*mult;E=sig[h]*sm-2*n
            if E<=0 or 3*E>=2*h:continue
            pp=sp[h];u=h
            while u%pp==0:u//=pp
            if E>=2*u*pp:continue
            st,found,res=search(u,sig[u],pp,E,False)
            if any(r['n']==str(n) and r['mersenne_exponents']==stamps for r in found):
                plants.append(dict(found=found,stats=dict(st),unresolved=len(res)));break
    return plants
def main():
    a=argparse.ArgumentParser();a.add_argument('hmax',type=int);a.add_argument('pmax',type=int);a.add_argument('--label',default='');args=a.parse_args()
    H,P=args.hmax,args.pmax;sp,sig=factortables(max(H,100000));stats=Counter();n=0;pending=[];maxhit=0;worst=None
    ps=[i for i in range(3,P+1,2) if prime(i)]
    for h in range(1,H+1,2):
        if gcd(h,sig[h])!=1 or sig[h]>=2*h:stats['incompatible_core']+=1;continue
        for p in ps:
            if h%p==0 or sig[h]%p==0:continue
            st,found,res=search(h,sig[h],p);n+=1;stats.update(st)
            if res:pending.append((h,p,res))
            if st['axis_prefixes']+st['fixed_prefixes']>maxhit:
                maxhit=st['axis_prefixes']+st['fixed_prefixes'];worst=(h,p,maxhit)
    pc=plants(sp,sig)
    assert len(pc)>=2
    out=dict(hmax=H,pmax=P,cones=n,stats=dict(stats),max_nodes=worst,pending=pending,plants=pc)
    path=root/f'mersenne-completion-{H}-{P}{args.label}.json';path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(H,P,n,dict(stats),worst,'pending',len(pending),'plants',len(pc),flush=True)
if __name__=='__main__':main()
