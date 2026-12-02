"""Census product progressions for every remaining type-A prime pair."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
M=815634435
S=2*M-6

def small_prime_table(limit):
    flags=bytearray(b"\1")*(limit+1)
    flags[:2]=b"\0\0"
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p]=bytes((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if flags[p]]
REL=((4,-4),(2,-2),(6,-2),(4,2),(6,2),(10,2))
LOW=M-4;HIGH=991200103
assert S*(LOW+1)*(M+27)*(3*M+1)**3<=2*M*LOW*(M+26)*(3*M)**3

def progress(x,d,j):
    y=x+d;e=M+x+j
    if e%36 not in (6,30):return
    c=M*x*y;b=S*(x+1)*(y+1);g=gcd(2*c,8*b)
    if e%g:return
    z0=e+1;w0=e+3
    h=2*c*z0*w0-b*(z0+1)*(w0+1)
    assert h>0,(x,d,j)
    cap=z0*w0*(b*(z0+1)*(w0+1)-e)//h
    mod=8*b//g;res=(-e//g*pow(2*c//g,-1,mod))%mod
    low=z0*w0*(e+5)
    first=low+(res-low)%mod
    if cap>=first:yield (x,d,j,c,b,e,first,mod,1+(cap-first)//mod)

def primes(low,high):
    if not low%2:low+=1
    size=1<<17
    base=small_prime_table(isqrt(high+10))
    for first in range(low,high+1,2*size):
        n=min(size,(high-first)//2+1);u=n+5
        flags=bytearray(b'\1')*u
        for p in base:
            v=(-first*((p+1)//2))%p
            if v<u:flags[v::p]=bytes((u-v-1)//p+1)
        lane=int.from_bytes(flags,'little')
        for d,j in REL:
            both=(lane & lane>>(4*d)).to_bytes(u,'little');k=both.find(b'\1',0,n)
            while k>=0:
                x=first+2*k
                yield from progress(x,d,j)
                k=both.find(b'\1',k+1,n)

def census(low,high):
    st=Counter();mx=(0,);hist=Counter()
    for x,d,j,c,b,e,first,mod,num in primes(low,high):
        st['rows']+=1;st['products']+=num;mx=max(mx,(num,x,d,j));hist[num.bit_length()]+=1
    if (low,high)==(LOW,HIGH):
        assert (st['rows'],st['products'],mx)==(418288,29530313,(1017366,815636837,2,-2))
    print(low,high,st,'largest row',mx,'row lengths by bit length',dict(sorted(hist.items())),flush=True)

if __name__=='__main__':
    low,high=tuple(map(int,sys.argv[1:])) if len(sys.argv)>1 else (LOW,HIGH)
    census(low,high)
