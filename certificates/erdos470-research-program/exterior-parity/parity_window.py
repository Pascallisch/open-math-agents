"""Exact smooth parity and forced divisor test on the five surviving kernels."""
from functools import cache
from math import prod, gcd
from sys import argv
from sympy import factorint
from collections import Counter
from fractions import Fraction

P0=524309
SMALL=(3,11,13,23,29,31)
BIG=(5,7,11,13,17,19,29,31)
KERNELS=((6,3,SMALL),(6,93,SMALL),(10,32395,BIG),(18,31,SMALL),(18,62031,SMALL))

@cache
def prime_factors(r,e):
    return tuple(factorint((r**(e+1)-1)//(r-1)))

def run(E,d,support,threshold,prime_floor=P0):
    # Geometric comparison with the support of the squarefree kernel prescribed
    start=tuple((r,r if d%r==0 else r*r,1 if d%r==0 else 2) for r in support)
    def allow(n,f,ps,all_odd_fixed):
        g=gcd(2*n,f)
        if E%g:return False
        mod=f//g
        # n is the floor with prescribed parity. N/n is an odd square.
        if (2*n//g+E//g)%gcd(8,mod):return False
        if all_odd_fixed and (2*d+E)%16 and (f&-f)!=((2*d+E)&-(2*d+E)):return False
        for ell in ps:
            if ell==2 or mod%ell:continue
            val=-(2*n//g)*(E//g)
            order=0
            while val%ell==0:
                val//=ell;order+=1
            if mod%ell**(order+1)==0 and (order%2 or pow(val%ell,(ell-1)//2,ell)!=1):return False
        return True
    stack=[(1,1,(),frozenset(),start)]
    seen=0;stat=Counter();hits=[]
    while stack:
        nf,sf,fixed,ps,left=stack.pop();seen+=1
        n=nf*prod(x for r,x,e in left)
        low=sf*prod((r*x-1)//(r-1) for r,x,e in left)
        upper_n=sf*prod(r for r,x,e in left)
        upper_d=nf*prod(r-1 for r,x,e in left)
        if low>=2*n or upper_n*prime_floor**2<=2*(prime_floor-1)**2*upper_d:
            stat['index']+=1;continue
        odds=[r for r,x,e in left if d%r==0]
        fs=sf*prod(r+1 for r in odds)
        primes=ps.union(*(prime_factors(r,1) for r in odds))
        if not allow(n,fs,primes,not odds):
            stat['local']+=1;continue
        if not left or min(r*x for r,x,e in left)>=threshold:
            hits.append((fixed,left,n,low,upper_n,upper_d));continue
        r,x,e=min(left,key=lambda z:z[0]*z[1]);rest=tuple(z for z in left if z[0]!=r)
        stack.append((nf,sf,fixed,ps,rest+((r,x*r*r,e+2),)))
        stack.append((nf*x,sf*((r*x-1)//(r-1)),fixed+((r,e),),ps.union(prime_factors(r,e)),rest))
    print('E',E,'d',d,'visited',seen,'pruned',dict(stat),'surviving cells',len(hits),flush=True)
    if hits:
        # For a core ceiling < 2*(1-1/P0) both outer primes are bounded.
        safe=[h for h in hits if h[4]*prime_floor < 2*(prime_floor-1)*h[5]]
        print('No-pole cells',len(safe),'pole cells',len(hits)-len(safe),flush=True)
        for h in hits[:2]:print('sample fixed',h[0],'free',[(r,e) for r,x,e in h[1]],flush=True)
    return hits
if __name__=='__main__':
    for E,d,s in KERNELS:run(E,d,s,int(argv[1]))
