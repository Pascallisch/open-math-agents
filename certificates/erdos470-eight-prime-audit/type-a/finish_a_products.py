"""Check the divisor-sum identity at every possible third prime found by batch gcd."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from residual_a import LOW,HIGH,primes

@lru_cache(None)
def prime_divisors(value):
    # Every factor of this squarefree gcd is one of the primary sieve's
    # exact primes. Two such factors already exceed the upper interval.
    lo,hi=2*815634435-8,3*815634435
    if value<=hi:
        assert value>lo
        return (value,)
    # Brent's cycle method finds a split. The final exact multiplication
    # and factor bounds certify the split regardless of the discovery method.
    c=0
    while True:
        c+=1;y=2;size=1;g=1
        while g==1 and size<=2**21:
            old=y
            for _ in range(size):y=(y*y+c)%value
            for start in range(0,size,64):
                saved=y;batch=1
                for _ in range(min(64,size-start)):
                    y=(y*y+c)%value;batch=batch*abs(old-y)%value
                g=gcd(batch,value)
                if g!=1:break
            size*=2
        if g==value:
            g=1
            while g==1:
                saved=(saved*saved+c)%value;g=gcd(abs(old-saved),value)
        if 1<g<value:break
    factors=prime_divisors(g)+prime_divisors(value//g)
    assert prod(factors)==value and len(set(factors))==len(factors)
    return factors


def check(path):
    expected='41cca1b4015e6bac97106b31a4d251149998f1979e1686090dbcfd61d45ab449'
    lines=Path(path).read_bytes().splitlines(keepends=True)
    assert sha256(b''.join(sorted(lines))).hexdigest()==expected
    possible={}
    with open(path) as f:
        for row in f:
            r,g=map(int,row.split());assert r%g==0
            if r in possible:assert possible[r]==g
            possible[r]=g
    seen=set();st=Counter();restrictions=[]
    for x,d,j,c,b,e,first,step,num in primes(LOW,HIGH):
        for r in range(first,first+step*num,step):
            if r not in possible:continue
            seen.add(r);st['gcd rows']+=1
            H,rem=divmod(2*c*r+e,b);assert not rem
            for z in prime_divisors(possible[r]):
                if z<=e:continue
                st['admissible z']+=1
                m,r1=divmod(r,z);v,r2=divmod(H,z+1)
                assert not r1
                if r2:continue
                st['divisible z+1']+=1
                # v=(w+1)(t+1), m=wt, so v-m-1=w+t.
                u=v-m-1;disc=u*u-4*m
                if disc<0:continue
                h=isqrt(disc)
                if h*h!=disc or (u-h)%2:continue
                w,t=(u-h)//2,(u+h)//2
                if z<w<t:restrictions.append((x,x+d,z,w,t,e))
    assert seen==possible.keys()
    print('distinct products',len(seen),'checks',dict(st),'ordered completions',restrictions)
    assert not restrictions
    assert (len(seen),st['gcd rows'],st['admissible z'],st['divisible z+1'])==(15583,15583,15569,0)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check(sys.argv[1])
