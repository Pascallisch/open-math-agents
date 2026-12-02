"""Minimum t passing the exact prefix congruence, across all exponents of 25."""
from math import prod,gcd,lcm
from pathlib import Path
import sys

def two_primes(h,s,r,x):
    half=1<<(r-1)
    return 6*x*h-half*s*(5*x-1),30*h+half*s*(3*h-25),54*half*h*s

def scan(ps,r):
    h=prod(ps);s=prod(p+1 for p in ps);_,rhs,mod=two_primes(h,s,r,25)
    start=25%mod;x=start;period=0;record=None;usable=0
    while True:
        period+=1
        coef,_,_=two_primes(h,s,r,x);g=gcd(coef,mod)
        if rhs%g==0 and gcd(h,5*x-1)==1:
            step=mod//g;res=((rhs//g)*pow(coef//g,-1,step))%step
            val=res or step;usable+=1
            if record is None or val<record[0]:record=(val,period,step)
        x=x*25%mod
        if x==start:break
    val,a,step=record
    print('support',ps,'remaining',r,'period',period,'admissible classes',usable,'min t',val,'at a',a,'t step',step,flush=True)
    return val

if __name__=='__main__':
    scan((13,19,31),7);scan((13,19,43),7)
