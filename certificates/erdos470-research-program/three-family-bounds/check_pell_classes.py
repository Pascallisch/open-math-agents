"""Independent minimal-unit test and complete census in the stated output-kernel window."""
from collections import Counter
from math import gcd,isqrt
import argparse
from hashlib import sha256

def prime_list(limit):
    sieve=bytearray(b'\1')*(limit+1)
    sieve[:2]=b'\0\0'
    for i in range(2,isqrt(limit)+1):
        if sieve[i]:
            start=i*i
            sieve[start::i]=bytes((limit-start)//i+1)
    return [i for i,v in enumerate(sieve) if v]

def factor_blocks(n,primes):
    for p in primes:
        if p>n:break
        if n%p==0:
            a=0
            while n%p==0:n//=p;a+=1
            yield p,a
    if n>1:yield n,0

def least_unit(D):
    a0=isqrt(D);assert a0*a0<D
    a=a0;m=0;den=1
    P,Pold=1,0;Q,Qold=0,1
    while True:
        P,Pold=a*P+Pold,P
        Q,Qold=a*Q+Qold,Q
        if P*P-D*Q*Q==1:return P,Q
        m=den*a-m;den=(D-m*m)//den;a=(a0+m)//den

def first_point(s):
    U,V=least_unit(6*s)
    if (U+1)%6 or (U-1)%(4*s):return None
    x=isqrt((U+1)//6);y=isqrt((U-1)//(4*s))
    if 6*x*x!=U+1 or 4*s*y*y!=U-1:return None
    assert 2*x*y==V and 3*x*x-2*s*y*y==1
    return x,y,U,V

def divisor_verdict(x,target,primes):
    # For each known block, divisibility and a lower/upper bound for the
    # unknown factors independently suffice to exclude most points.
    rem=x;known=1
    for p in primes:
        if rem%p==0:
            w=1
            while rem%p==0:
                rem//=p;w*=p*p
            known*=(p*w-1)//(p-1)
            if target%known:return False
        if rem==1:return known==target
        if p in (31,101,503,2003,10007,29989):
            basic=known*rem**2
            if target<=basic:return False
            k=0;bound=1
            while bound<=rem//(p+1):
                k+=1;bound*=p+1
            if target*p**k>=basic*(p+1)**k:return False
    return None

def run(limit,digits):
    primes=prime_list(max(30000,limit))
    cap=10**digits;count=Counter();escaped=[];signed_controls=[];digest=sha256();remaining=[]
    for s in range(1,limit+1,12):
        fs=list(factor_blocks(s,primes))
        if any(e!=1 or p%12 not in (1,11) for p,e in fs):continue
        count['classes']+=1
        root=first_point(s)
        if root is None:continue
        x,y,U,V=root
        count['soluble']+=1
        if x%3==0:count['all points divisible by 3']+=1
        else:
            remaining.append(s)
            if s>1:count['soluble with 3-free minimum, s>1']+=1
        while x<=cap:
            count['points']+=1
            if x>1 and x%2 and x%3:
                count['eligible']+=1
                assert 3*x*x==2*s*y*y+1
                digest.update(f'{s} {x} {y}\n'.encode())
                status=divisor_verdict(x,s*y*y,primes)
                if status is None:escaped.append((s,x))
                if status is True:
                    print('ALERT possible square companion',s,x,flush=True)
                    raise RuntimeError('Independent verification required')
            elif x<=100000 and divisor_verdict(x,s*y*y,primes):
                signed_controls.append((s,x,y))
            x,y=U*x+2*s*V*y,3*V*x+U*y
    print('upper kernel',limit,'upper root power of ten',digits,'counts',dict(count))
    print('controls',signed_controls,'undecided',len(escaped),'ordered eligible-point SHA256',digest.hexdigest())
    print('first twenty soluble kernels with 3-free minimum',remaining[:20])
    assert {x for _,x,_ in signed_controls}>={1,3,9,27,81}
    if escaped:
        from pathlib import Path
        Path(__file__).with_name('pending-pell.txt').write_text('\n'.join(f'{s} {x}' for s,x in escaped))
    return escaped
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('limit',type=int);parser.add_argument('digits',type=int)
    args=parser.parse_args();run(args.limit,args.digits)
