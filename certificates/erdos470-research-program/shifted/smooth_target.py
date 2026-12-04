"""Exact four-dimensional smooth-shift target boxes for squarefree excess two."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys

B=1000000
def divisors(Q,exponents):
    row=[1]
    for q,e in zip(Q,exponents):
        last=row.copy()
        for _ in range(e):
            last=[q*n for n in last]
            row.extend(last)
    return row

def smooth(Q,ceiling):
    vals=[2]
    for q in Q:
        block=vals.copy()
        while block:
            block=[n*q for n in block if n*q<=ceiling]
            vals.extend(block)
    return vals

def prep(Q):
    flags=bytearray([1])*(B+1);flags[:2]=bytes(2)
    for p in range(2,isqrt(B)+1):
        if flags[p]:flags[p*p::p]=bytes(len(flags[p*p::p]))
    sm=smooth(Q,B)
    P=sorted(n-1 for n in sm if flags[n-1] and n-1 not in Q)
    mass=prod(F(q,q-1) for q in Q[1:])
    tail=(mass-sum(F(1,n) for n in sm))*F(B+1,B)
    upper=prod(F(p+1,p) for p in P)/(1-tail)
    forced=[p for p in P if upper*p<2*(p+1)]
    assert 0<tail<1
    return P,forced,upper,tail

def residues(q,lo,w,M):
    z=pow(q,lo,M);L=[]
    for e in range(lo,lo+w):
        L.append(z)
        z=z*q%M
    return L

def matches(Q,bottom,w,M,target,st):
    A,B0,C,D=bottom[:4]
    u,v,x,y=[residues(q,lo,w,M) for q,lo in zip(Q[:4],bottom[:4])]
    # Store all exponent witnesses, including possible collisions.
    left={}
    for i,n in enumerate(u):
        for j,m in enumerate(v):
            h=n*m%M;z=i*w+j
            if h not in left:left[h]=z
            elif isinstance(left[h],int):left[h]=[left[h],z]
            else:left[h].append(z)
    st['left_residues']=len(left)
    xx=[pow(t,-1,M) for t in x]
    yy=[target*pow(t,-1,M)%M for t in y]
    extra=[((),1)] if len(Q)==4 else [((bottom[4]+i,),pow(t,-1,M)) for i,t in enumerate(residues(Q[4],bottom[4],w,M))]
    for suffix,h in extra:
        for k,n in enumerate(xx):
            nh=n*h%M
            for l,m in enumerate(yy):
                z=left.get(nh*m%M)
                if z is not None:
                    for code in ([z] if isinstance(z,int) else z):
                        i,j=divmod(code,w)
                        yield (A+i,B0+j,C+k,D+l)+suffix

def subset_realizations(N,M,Ds):
    # Any genuine support is among these options. Composite proxies are kept.
    vals=sorted({d-1 for d in Ds if d>=3 and (d-1)**2<M and N%(d-1)==0},reverse=True)
    solutions=[]
    def walk(n,m,i,sel):
        if n==1:
            if m==1:solutions.append(sel)
            return
        for j in range(i,len(vals)):
            p=vals[j]
            if n%p==0 and m%(p+1)==0:
                walk(n//p,m//(p+1),j+1,sel+[p])
    walk(N,M,0,[])
    return solutions

def control():
    N=3*5*7*11;M=4*6*8*12
    actual=subset_realizations(N,M,divisors((2,3),(8,2)))
    assert sorted([3,5,7,11],reverse=True) in actual
    Q=(2,3,13,19);H=5*7*11*17
    e=(5,6,7,8);target=prod(q**i for q,i in zip(Q,e))%H;st=Counter()
    answers=list(matches(Q,(3,4,5,6),8,H,target,st))
    assert e in answers
    return dict(N=N,sigma=M,actual=actual,planted=e,matches=len(answers))

def run_set(Q,w,shift):
    P,forced,U,tail=prep(Q)
    assert U>2 and forced
    H=prod(forced);V=prod(p+1 for p in forced);W=V;lo=[]
    for q in Q:
        v=0
        while W%q==0:v+=1;W//=q
        lo.append(max(1,v-(q==2))+shift)
    assert W==1
    others=[p for p in P if p not in forced]
    st=Counter();examples=[];todo=[]
    start=prod(F(p+1,p) for p in forced)
    for ex in matches(Q,lo,w,H,1,st):
        st['forced_congruence_hits']+=1
        x=prod(q**i for q,i in zip(Q,ex));N=x-1;M=2*x
        if any(N%(p*p)==0 for p in forced):
            st['square_factor']+=1
            continue
        # Remove a base absent from the actual N; the exact rational excess
        # index upper bound shrinks monotonically from the all-base bound.
        upper=U
        for p in others:
            if N%p:
                upper=upper*p/(p+1)
                if upper<=2:break
        if upper<=2:
            st['individual_index_exclusions']+=1
            continue
        # Since all forced prime factors are accounted for, each remaining
        # shifted divisor must divide M/V. Its even-divisor list is finite.
        residual=[i+(q==2) for q,i in zip(Q,ex)]
        V0=V
        for i,q in enumerate(Q):
            while not V0%q:residual[i]-=1;V0//=q
        size=prod(i+1 for i in residual)
        if size>2000000:
            todo.append(dict(exponents=ex,residual_divisors=size));continue
        A=N//H;C=M//V
        # The production sqrt bound uses original M. The residual right-hand
        # side may be much smaller, so inspect every residual shift directly.
        ds=divisors(Q,residual)
        vals=sorted({d-1 for d in ds if d>=4 and d%2==0 and (d-1)**2<M and A%(d-1)==0},reverse=True)
        def close(n,m,i,f):
            if n==1:
                if m==1:
                    rec=dict(N=N,sigma=M,exponents=ex,forced=forced,extra=f)
                    Path(__file__).with_name('ALERT-SMOOTH-E2-ARITHMETIC.json').write_text(json.dumps(rec));raise RuntimeError(rec)
                return
            for j in range(i,len(vals)):
                p=vals[j]
                if n%p==0 and m%(p+1)==0:close(n//p,m//(p+1),j+1,f+[p])
        close(A,C,0,[])
        st['shifted_product_exclusions']+=1
    return dict(odd_shifts=Q[1:],forced=forced,bounds=[(i,i+w-1) for i in lo],input_tuples=w**len(Q),st=st,unresolved=todo,control=control())

if __name__=='__main__':
    s,w,shift,*extra=map(int,sys.argv[1:])
    assert len(extra)<=1
    z=run_set((2,3,s,19,*extra),w,shift)
    out=Path(__file__).with_name('smooth-e2-'+'-'.join(sys.argv[1:])+'.json')
    out.write_text(json.dumps(z));print(out.name,z['bounds'],z['st'],'unresolved',len(z['unresolved']),flush=True)
