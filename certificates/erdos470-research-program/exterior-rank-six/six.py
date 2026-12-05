"""Two-exterior rank six. Exact q intervals for each p, with no prespecified q ceiling."""
from math import gcd,isqrt,prod
from fractions import Fraction
from pathlib import Path
from sys import argv
import runpy

P0=524309
MAX_P=2553500
directory=Path(__file__).resolve().parent
refiner=directory/'exact_tails.py'
if not refiner.exists():
    refiner=directory.parent/'ninetyninth/exact_tails.py'
refine=runpy.run_path(str(refiner))['refine']

def sig(p,e):
    return (p**(e+1)-1)//(p-1)

def sieve(bound):
    s=bytearray([1])*(bound+1)
    s[:2]=b'\0\0'
    for r in range(2,isqrt(bound)+1):
        if s[r]:
            s[r*r::r]=bytes((bound-r*r)//r+1)
    return [p for p in range(P0,bound+1) if s[p]]

def run_case(b,primes):
    if b==0:
        n=3**7*7**3*19**3*13**4
        s=prod(sig(r,e) for r,e in ((3,7),(7,3),(19,3),(13,4)))
        fixed=(n,s);tails=();cap=Fraction(s,n)
    else:
        m=3**9*7**3*19**2
        sm=sig(3,9)*sig(7,3)*sig(19,2)
        e=22 if b==-1 else b
        n=m*13**e;s=sm*sig(13,e)
        if b==-1:
            fixed=(m,sm);tails=((13,13**e,169),);cap=Fraction(13*sm,12*m)
        else:
            fixed=(n,s);tails=();cap=Fraction(s,n)
    A,B=cap.as_integer_ratio()
    cutoff=(4*B-1)//(2*B-A)
    assert cutoff<=MAX_P
    if not tails and 18%gcd(n,s):
        print(b,'fixed core gcd excludes',gcd(n,s),flush=True);return set()
    totals=[0]*5;maxq=0;found=set()
    for p in primes:
        if p>cutoff:break
        for i in (1,2):
            x=p**i; sx=sig(p,i)
            h=n*x; sh=s*sx
            if sh>=2*h:continue
            au=A*(p+1 if i==1 else p); bu=B*(p if i==1 else p-1)
            gap=2*bu-au
            if gap<=0:raise ValueError(('unbounded q interval',b,p,i))
            hi=(2*bu-1)//gap
            lo=max(p+1,-(-(sh-18)//(2*h-sh)))
            if lo>hi:continue
            maxq=max(maxq,hi)
            totals[0]+=1
            for q in range(lo if lo%2 else lo+1,hi+1,2):
                totals[1]+=1
                for j in (1,2):
                    qu=q+1 if j==1 else q
                    qv=q if j==1 else q-1
                    if au*qu<=2*bu*qv:continue
                    nq=q**j;sq=sig(q,j)
                    if sh*sq-2*h*nq>18:continue
                    totals[2]+=1
                    m,sm=fixed
                    free=tails
                    for prime,k in ((p,i),(q,j)):
                        if k==1:m*=prime;sm*=prime+1
                        else:free+=((prime,prime**2,prime),)
                    v,hs=refine(m,sm,free,{6,18});totals[3]+=v
                    for N,E in hs:found.add((N,E,p,q,b))
    print('cell',b,'p_upper',cutoff,'q_upper_seen',maxq,'nonempty p classes,odd q,retained,boxes',totals[:4],'hits',len(found),flush=True)
    return found
if __name__=='__main__':
    primes=sieve(MAX_P)
    allhits=set()
    for b in (0,*range(4,22,2),-1):
        allhits.update(run_case(b,primes))
    print('all geometric-equation hits',sorted(allhits))
