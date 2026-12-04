"""Search an unbounded outside prime with all input exponents unbounded."""
from functools import cache
from fractions import Fraction
from itertools import combinations
from math import prod, isqrt
from collections import Counter
import argparse,json

@cache
def prime(n):
    return n>=2 and (n==2 or n%2==1 and all(n%i for i in range(3,isqrt(n)+1,2)))

@cache
def period(p,q):
    if p%q==1: return q
    v=p%q; k=1
    while v!=1:
        k+=1; v=v*p%q
    return k

def next_exp(b,ds):
    b+=1
    while any((b+1)%m==0 for m in ds):
        b+=1
    return b

def scan(cap,target=2):
    assert target==2 or (target==74 and cap==5)
    ps=[p for p in range(3,cap+1,2) if prime(p)]
    count=Counter(); hits=set()
    def leaf(n,s,top,layers):
        count['fixed external nodes']+=1
        if s>=2*n:
            if s==2*n+target: hits.add(n)
            return
        if top<=2 or not layers:
            return
        v,p,e,orders=min(layers)
        s0=s//((v-1)//(p-1));h=n//(v//p)
        if len(layers)==1:
            coefficient=2*h-(2*h-s0)*p
            if coefficient>0:
                power,left=divmod(s0+target*(p-1),coefficient)
                if left==0 and power>=v//p:
                    tmp=power
                    while tmp%p==0:
                        tmp//=p
                    if tmp==1: hits.add(h*power)
            return
        new=next_exp(e,orders);V=p**(new+1)
        rest=tuple(z for z in layers if z[1]!=p)
        leaf(n,s,top*Fraction(v-1,v),rest)
        leaf(h*(V//p),s0*((V-1)//(p-1)),top,rest+((V,p,new,orders),))
    def outer(n,s,top,layers,minimum,maximum):
        count['smooth body nodes']+=1
        d=2*n-s
        if d<=0:
            if d==0: return
            # N would have an abundant proper divisor, forcing excess > 2.
            return
        minimum=max(minimum,-((target-s)//d))
        if top < 2:
            lim=2/(2-top)
            hi=(lim.numerator-1)//lim.denominator
            maximum=hi if maximum is None else min(maximum,hi)
        if maximum is not None and (maximum-minimum<=4 or not layers):
            for q in range(minimum,maximum+1):
                if prime(q):
                    leaf(n*q,s*(q+1),top*Fraction(q,q-1),layers+((q*q,q,1,()),))
            return
        assert layers
        v,p,e,orders=min(layers)
        rest=tuple(z for z in layers if z[1]!=p)
        new=next_exp(e,orders);V=p**(new+1)
        outer(n,s,top*Fraction(v-1,v),rest,minimum,maximum)
        outer(n*(V//v),s//((v-1)//(p-1))*((V-1)//(p-1)),top,
              rest+((V,p,new,orders),),minimum,maximum)
    for k in range(len(ps)+1):
        for supp in combinations(ps,k):
            vals=[]
            for p in supp:
                orders=tuple(sorted({period(p,q) for q in supp if p!=q}))
                e=next_exp(0,orders)
                vals.append((p**(e+1),p,e,orders))
            n=prod(v//p for v,p,_,_ in vals)
            s=prod((v-1)//(p-1) for v,p,_,_ in vals)
            top=prod((Fraction(p,p-1) for p in supp),start=Fraction(1))
            outer(n,s,top,tuple(vals),cap+1,None)
    print(json.dumps(dict(small_prime_ceiling=cap,external_prime='unbounded',
                          counts=count,solutions=sorted(hits))),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cap',type=int)
    parser.add_argument('--control',action='store_true')
    args=parser.parse_args()
    scan(args.cap,74 if args.control else 2)
