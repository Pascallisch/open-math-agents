"""Invert the forced product at the minimum abundance rank for a supplier budget."""
from math import gcd,prod,isqrt
from pathlib import Path
from runpy import run_path
from sys import set_int_max_str_digits
set_int_max_str_digits(0)
primes_to=run_path(str(Path(__file__).with_name('valuation.py')))['primes_to']

def F(x):return x*x+x+1
def model(allowed,cap):
    chosen=[]
    count=0
    num,den=4,7
    free_after=[]
    for p in allowed:
        marked=(F(p)%7==0)
        if marked and count==cap:
            continue
        count+=marked
        chosen.append(p)
        num*=F(p)
        den*=p*p
        if num>den:break
    else:
        return None
    # Candidates already discarded because a previous supplier used the budget
    # can become available when the omitted member is itself a supplier.
    taken=set(chosen)
    free=next(p for p in allowed if p not in taken and F(p)%7)
    either=next(p for p in allowed if p not in taken)
    fixed=[]
    for p in chosen:
        t=either if count<cap or F(p)%7==0 else free
        if num*p*p*F(t)<=den*t*t*F(p):
            fixed.append(p)
    last=chosen[-1]
    c=num//F(last); deficit=den//(last*last)-c
    assert deficit>0
    limit=(c+isqrt(c*c+4*c*deficit))//(2*deficit)
    W=prod(fixed);S=prod(map(F,fixed));M=S//gcd(7,S)
    r=(-3*pow(W*W,-1,M))%M
    u=limit**(2*(len(chosen)-len(fixed)))
    return [len(chosen), len(fixed),limit,len(str(r)),len(str(u)),u<r]
if __name__=='__main__':
    primes=primes_to(120000)
    print('omitted cap -> minimal rank, forced count, max prime, residue digits, square bound digits, excluded')
    for omit in (23,11):
        for cap in [1,2,3,4,5,6,7,8,9,10,12,16,20,30,40,50,60,70,100,500]:
            print(omit,cap,model([p for p in primes if p!=omit],cap),flush=True)
