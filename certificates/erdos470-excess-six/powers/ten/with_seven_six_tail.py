"""Search six prime variables, without a bound on the final pair, in a selected first-prime interval."""
from collections import Counter
from bisect import bisect_left,bisect_right
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four-prime-replay'))
from four import A,B,primes,roots
from four_verify import tail
LIMIT=500000
PRIMES=tuple(primes(7,LIMIT))
def upper(b,a,r,low):
    hi=max(2,low)
    while b*(hi+1)**r>a*hi**r:hi*=2
    left=low-1
    while left+1<hi:
        m=(left+hi)//2
        if b*(m+1)**r>a*m**r:left=m
        else:hi=m
    return left

def visit(b,a,last,left,prefix,c,mode):
    if left==2:
        c['terminal prefixes']+=1
        solver=roots if mode=='product' else tail
        for r,s in solver(a,b,last,c,8000):
            raise ArithmeticError(('ordered integer completion',prefix,r,s))
        return
    low=max(last+1,b//(a-b)+1)
    hi=upper(b,a,left,low)
    if hi<low:return
    assert hi<=LIMIT,(prefix,hi)
    for i in range(bisect_left(PRIMES,low),bisect_right(PRIMES,hi)):
        q=PRIMES[i]
        if gcd(a*q,b*(q+1))!=1:continue
        visit(b*(q+1),a*q,q,left-1,prefix+(q,),c,mode)

def run(low,high,mode):
    assert 23342<low<=high and mode in ('product','sum')
    cap=upper(A,B,6,A//(B-A)+1)
    assert cap==140057
    rows={}
    for p in PRIMES[bisect_left(PRIMES,low):bisect_right(PRIMES,min(high,cap))]:
        if gcd(B*p,A*(p+1))!=1:continue
        c=Counter();visit(A*(p+1),B*p,p,5,(p,),c,mode)
        rows[p]=c['terminal prefixes']
    return rows
def main():
    core=3**6*7*11*19*61
    assert core==3*B and (3**7-1)//2*8*12*20*62==6*A
    modulus=64*A
    residue=(-pow(B,-1,modulus))%modulus
    while residue%3!=1:residue+=modulus
    assert (3*modulus,residue)==(4163543040,1121207071)
    assert core*(6*A)**6//(B-A)**6==491004968061157844921047197618322716631
    p=23371
    assert core*p*(5*A*(p+1))**5//(B*p-A*(p+1))**5==12069652636777720877831388003904662271786550047452699
    products=run(138000,140057,'product')
    sums=run(138000,140057,'sum')
    assert sums==products and len(sums)==59
    print('first prime at least 138000; fifth cofactor prime count',len(sums),'first and last',min(sums),max(sums),
          'matched four-prime prefixes',sum(sums.values()),'ordered completions',0)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
