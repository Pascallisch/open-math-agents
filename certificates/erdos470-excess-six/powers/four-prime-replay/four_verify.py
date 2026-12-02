"""Independent fixed-prefix verification via a single sum residue and two-factor divisors."""
from collections import Counter
from array import array
from argparse import ArgumentParser
from bisect import bisect_left,bisect_right
from math import gcd,isqrt,prod
from flint import fmpz

A = 21685120
B = 21686049

def prime_table(limit):
    # Index i represents the odd integer 2i+1. Actual primes are all 1 mod 6.
    flags=bytearray([1])*((limit+1)//2)
    flags[0]=0
    for i in range(1,(isqrt(limit)+1)//2):
        if flags[i]:
            t=2*i+1
            j=t*t//2
            flags[j::t]=bytes((len(flags)-1-j)//t+1)
    return array('I',(2*i+1 for i in range(3,len(flags),3) if flags[i] and gcd(2*i+2,B)==1))

def qrange(p):
    b=A*(p+1);d=B*p-b
    lb=max(p,b//d)+1
    # Necessity follows by replacing all three ordered primes by their smallest.
    def allowed(q):
        return b*(q+1)**3>(b+d)*q**3
    ub=lb
    while allowed(ub):ub*=2
    left=lb-1
    while left+1<ub:
        mid=(left+ub)//2
        if allowed(mid):left=mid
        else: ub=mid
    return lb,left

def tail(c,b,q,cnt,cap=2400):
    # Divisibility of the target equation forces gcd(c,b)=1.
    d=c-b
    if gcd(c,b)!=1:return
    C=c*b-d
    assert d>0 and gcd(d,6*b)==1
    start=max(q+1,b//d+1)
    start+=(1-start)%6
    end=(b+isqrt(C-1))//d
    end-=(end-1)%6
    if end<start:return
    # For W=r+s=6w+2, b(W+1)-1 must vanish modulo d.
    residue=(1-3*b)*pow(6*b,-1,d)%d
    def sum_floor(r):
        return r+(b*(r+1)-1)//(d*r-b)
    wmin=(sum_floor(end)-2)//6
    first=wmin+(residue-wmin)%d
    # Choose the split using the derivative of W. Its exact location only changes cost.
    split=(b+isqrt(C//(d+1)))//d
    split=max(start,min(end+6,split))
    split+=(1-split)%6
    n_direct=(split-start)//6
    n_sum=max(0,((sum_floor(split)-2)//6-first)//d+1) if split<=end else 0
    if n_direct+n_sum>cap:
        fact=fmpz(C).factor()
        assert prod(int(k)**e for k,e in fact)==C and all(k.is_prime() for k,e in fact)
        divisors=[1]
        for k,e in fact:
            blocks=[]
            for j in range(e+1):blocks.extend(x*int(k)**j for x in divisors)
            divisors=blocks
        cnt['factorizations']+=1;cnt['divisors']+=len(divisors)
        for v in divisors:
            if v*v<=C:continue
            # v is the larger factor. First recover s to distinguish this method.
            s,rem=divmod(v+b,d)
            if rem or s%6!=1:continue
            r,rem=divmod(C//v+b,d)
            if rem==0 and q<r<s and r%6==1:yield r,s
        return
    cnt['direct']+=n_direct
    for r in range(start,split,6):
        s,rem=divmod(b*(r+1)-1,d*r-b)
        if rem==0 and s%6==1 and s>r:yield r,s
    cnt['sums']+=n_sum
    for w in range(first,first+n_sum*d,d):
        W=6*w+2
        T=(b*(W+1)-1)//d
        delta=W*W-4*T
        if delta<0:continue
        u=isqrt(delta)
        if u*u!=delta or (W-u)%2:continue
        r,s=(W-u)//2,(W+u)//2
        if split<=r<=end and s>r and r%6==s%6==1:yield r,s

def controls():
    # Choose actual coefficients matching the parity and mod-3 hypotheses.
    p,q,r,s=7,19,31,43
    P=p*q*r*s;S=(p+1)*(q+1)*(r+1)*(s+1)
    a=pow(S,-1,P)
    for k in range(12):
        aa=a+k*P;bb=(aa*S-1)//P
        if aa%6==4 and bb%6==3:break
    else: raise ValueError('missing control')
    for cap in (0,20000):
        assert (r,s) in list(tail(bb*p*q,aa*(p+1)*(q+1),q,Counter(),cap))

def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('p_low',type=int);ap.add_argument('p_high',type=int)
    ap.add_argument('--q-low',type=int,default=1);ap.add_argument('--q-high',type=int,default=10**15)
    ap.add_argument('--descending',action='store_true')
    args=ap.parse_args()
    controls()
    ps=[p for p in prime_table(args.p_high) if p>=args.p_low and gcd(A*(p+1),B*p)==1]
    windows={p:(max(qrange(p)[0],args.q_low),min(qrange(p)[1],args.q_high)) for p in ps}
    qs=prime_table(max(10,max(u for l,u in windows.values())))
    for p in reversed(ps) if args.descending else ps:
        count=Counter()
        l,u=windows[p]
        for i in range(bisect_left(qs,l),bisect_right(qs,u)):
            q=qs[i];a=B*p*q;b=A*(p+1)*(q+1)
            if gcd(a,b)!=1:continue
            count['pq']+=1
            for r,s in tail(a,b,q,count):
                assert a*r*s+1==b*(r+1)*(s+1)
                print('integer completion',p,q,r,s,flush=True)
                if fmpz(r).is_prime() and fmpz(s).is_prime():
                    raise ArithmeticError(('witness',p,q,r,s))
        print('verified',p,'q interval',l,u,dict(count),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Require assertions')
    main()
