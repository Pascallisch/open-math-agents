"""Range over the last prime and all exponents when testing up to eight distinct primes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import prod
from pathlib import Path
from runpy import run_path
basic=run_path(str(Path(__file__).with_name('unrestricted_boxes.py')))
intervals=run_path(str(Path(__file__).with_name('profile_all.py')))
prime=basic['prime'];block=basic['block'];semiperfect=basic['semiperfect_core'];profile=intervals['seed_profile']

def support_caps(K,first=5):
    caps=[]
    def walk(ps):
        if not ps:U=Fraction(1)
        else:
            def upper(es,open_):
                vals=[block(p,a) for p,a in zip(ps,es)];s=prod(t for v,t in vals);n=prod(v for v,t in vals)
                if s>=2*n:return 0 # Independently known semiperfect at these shorter supports.
                A=prod(p if i in open_ else t for i,(p,(v,t)) in enumerate(zip(ps,vals)))
                B=prod(p-1 if i in open_ else v for i,(p,(v,t)) in enumerate(zip(ps,vals)))
                if A<2*B:return Fraction(A,B)
                i=min(open_, key=lambda i:ps[i]**(es[i]+1));a=list(es);a[i]+=1
                return max(upper(es,open_-{i}),upper(a,open_))
            U=upper([1]*len(ps),frozenset(range(len(ps))))
        if not U:return
        left=K-len(ps)
        if left==1:
            cap=(2*U.denominator-1)//(2*U.denominator-U.numerator)
            if cap>ps[-1]:caps.append((cap,ps))
            return
        for p in count(ps[-1]+2 if ps else first,2):
            if U.numerator*p**left<=2*U.denominator*(p-1)**left:break
            if prime(p):walk(ps+(p,))
    walk(());return sorted(caps)

@lru_cache(maxsize=60000)
def core_profile(ps,es):
    if len(ps)<3:return None
    if len(ps)>3:
        prev=core_profile(ps[:-1],es[:-1]);p=ps[-1]
        if prev:
            M,T,L,g=prev
            if p*g<=T-2*L+1:return M,T*block(p,es[-1])[1],L,g
    return profile(tuple(zip(ps,es)))

def check_range(ps,lower,upper):
    ct=Counter();npar=len(ps)
    @lru_cache(maxsize=90000)
    def fixed(es):
        vs=[block(p,a) for p,a in zip(ps,es)];s=prod(t for v,t in vs);m=prod(v for v,t in vs)
        return m,s,vs
    def dfs(es,free,lo,hi):
        ct['boxes']+=1
        if hi<lo:return
        if lo==hi and not prime(lo):return
        m,s,vs=fixed(es[:-1]);b=es[-1]
        if s>=2*m:return # All odd 3-free nondeficient prefixes through seven bases are semiperfect.
        A=1;B=1
        for i,(p,(v,t)) in enumerate(zip(ps,vs)):
            if i in free:A*=p;B*=p-1
            else:A*=t;B*=v
        if npar in free:A*=lo;B*=lo-1
        else:v,t=block(lo,b);A*=t;B*=v
        if A<=2*B:return
        vh,th=block(hi,b);Eh=s*th-2*m*vh
        if Eh>=0:
            pf=core_profile(ps,es[:-1])
            if pf:
                _,T,L,g=pf;vl,tl=block(lo,b);El=s*tl-2*m*vl
                if hi*g<=T-2*L+1 and min(El,Eh)>=L:
                    ct['ranges']+=1;return
            if lo==hi:
                semiperfect(ps+(lo,),es);ct['individual']+=1;return
            choose_prime=True
        else:
            if not free:choose_prime=True
            else:
                def gap(i):return (lo if i==npar else ps[i])**(es[i]+1)-1
                i=min(free,key=gap)
                choose_prime=lo<hi and (hi-lo)*gap(i)>=(lo-1)*(hi-1)
        if choose_prime:
            assert hi>lo
            mid=max(lo,min(hi-2,(2*lo*hi//(lo+hi))|1));dfs(es,free,lo,mid);dfs(es,free,mid+2,hi)
        else:
            ee=list(es);ee[i]+=1;dfs(es,free-{i},lo,hi);dfs(tuple(ee),free,lo,hi)
    dfs((1,)*(npar+1),frozenset(range(npar+1)),lower|1,upper if upper%2 else upper-1)
    return ct

if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--k',type=int,default=8);ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int,default=10**12);ap.add_argument('--list',action='store_true');ap.add_argument('--first',type=int,choices=(3,5),default=5);args=ap.parse_args();caps=support_caps(args.k,args.first)
    total=Counter()
    for j,(cap,ps) in enumerate(caps):
        if args.list:print(j,ps,cap);continue
        if args.start<=j<=args.stop:
            c=check_range(ps,ps[-1]+2,cap);print(j,ps,cap,dict(c),flush=True);total.update(c)
    print('totals',dict(total),flush=True)
