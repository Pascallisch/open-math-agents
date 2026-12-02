"""Independent bounded-total-exponent proof with an upfront Euler position."""
from bisect import bisect_left, bisect_right
from functools import lru_cache
from math import gcd,isqrt
from sys import argv

@lru_cache(None)
def primes(bound):
    sieve=bytearray([1])*(bound+1)
    sieve[:2]=bytes(2)
    for d in range(2,isqrt(bound)+1):
        if sieve[d]:sieve[d*d::d]=bytes((bound-d*d)//d+1)
    return tuple(i for i in range(5,bound+1) if sieve[i])

def exact_upper(n,s,left):
    # Test the exact Euler-factor upper bound at equal smallest possible bases.
    def possible(p):return s*p**left > 2*n*(p-1)**left
    lo,hi=1,2
    while possible(hi):lo,hi=hi,2*hi
    while lo+1<hi:
        b=(lo+hi)//2
        if possible(b):lo=b
        else:hi=b
    return lo

def replay(cap,k):
    count=[0,0,0,0]
    def visit(pos,eu,n,s,prev,extra):
        count[0]+=1
        if s>=2*n:return
        left=k-pos
        start=1 if pos==eu else 2
        stride=4 if pos==eu else 2
        if left==1:
            count[1]+=1
            for exp in range(start,start+extra+1,stride):
                d=2*n-s
                # Every admissible final q divides σ(prefix)-4. If its exponent
                # is at least 2 its value also lies strictly between s/d and s/d+1.
                if exp==1:
                    if (s-4)%d:continue
                    q=(s-4)//d
                else:q=s//d+1
                if q<=prev or (s-4)%q or (pos==eu and q%12!=1):continue
                count[2]+=1
                assert s*sum(q**j for j in range(exp+1))!=2*n*q**exp+4,(q,exp,n)
            return
        top=exact_upper(n,s,left)
        low=max(prev+1,s//(2*n-s)+1)
        if low>top:return
        table=primes(1<<top.bit_length())
        for p in table[bisect_left(table,low):bisect_right(table,top)]:
            if s%p==0 or (pos==eu and p%12!=1):continue
            for exp in range(start,start+extra+1,stride):
                pe=p**exp
                se=(p*pe-1)//(p-1)
                if gcd(n,se)!=1:continue
                visit(pos+1,eu,n*pe,s*se,p,extra-(exp-start))
    for euler_position in range(k):
        visit(0,euler_position,1,1,3,cap-(2*k-1))
    print('cap',cap,'distinct',k,'calls',count[0],'final_prefixes',count[1],'terminal_powers_after_congruences',count[2],flush=True)

if __name__=='__main__':
    cap=int(argv[1])
    for k in range(10,(cap+1)//2+1):
        replay(cap,k)
