"""Independent exact endpoints for Claude Duet's 40189c4b6 three-prime-power report."""
from collections import Counter
from math import isqrt
from sympy import isprime


def prime_list(n):
    z=bytearray(b'\1')*(n+1)
    for i in range(2,isqrt(n)+1):
        if z[i]:
            z[i*i:n+1:i]=bytes((n-i*i)//i+1)
    return [i for i in range(13,n+1) if z[i]]


def geom(p,e):
    return (p**(e+1)-1)//(p-1)


def main():
    primes=prime_list(75000)
    assert 2304*1201**3 < 2*1155*1200**3
    rows=0; maxq2=(0,); repeated=Counter(); farband=[]; alltail=[]; wide=[]
    max_seen_q=0
    for q1 in primes:
        if q1>1200:break
        for a in range(1,6):
            h1=1155*q1**a;s1=2304*geom(q1,a)
            d1=2*h1-s1
            if d1<=0:continue
            rows+=1
            cap=(2*h1+isqrt(2*h1*s1))//d1
            duets=float(2*h1/s1)
            assert int(1/(duets**.5-1))+3>=cap
            assert cap<=74689
            maxq2=max(maxq2,(cap,q1,a))
            for q2 in primes:
                if q2<=q1:continue
                if q2>cap:break
                for b in range(1,6):
                    h2=h1*q2**b;s2=s1*geom(q2,b);d=2*h2-s2
                    if d<=0:continue
                    h1del=1155*q1**(a-1)*q2**b;s1del=2304*geom(q1,a-1)*geom(q2,b)
                    h2del=h1*q2**(b-1);s2del=s1*geom(q2,b-1)
                    cuts=((h1del,s1del),(h2del,s2del))
                    if any(2*x<=y for x,y in cuts):continue
                    lo=max([q2+1]+[y//(2*x-y)+1 for x,y in cuts])
                    hi=(s2-1)//d
                    if (a,b)!=(1,1) and hi>=max(300000001,lo):
                        alltail.append((q1,a,q2,b,lo,hi))
                    cprime,rem=divmod(s2,d)
                    q=cprime+1
                    if q<=q2 or not rem or not isprime(q):continue
                    max_seen_q=max(max_seen_q,q)
                    if q>300000000:wide.append((q1,a,q2,b,q))
                    K=2*h2-d*q
                    for c in range(2,6):
                        if not K*q**(c-1)<s2<K*q**c:continue
                        sc=geom(q,c)
                        if all(y*sc<2*x*q**c for x,y in cuts):
                            repeated[a,b,c]+=1
                            if q>300000000:farband.append((q1,a,q2,b,q,c))
    assert rows==600 and maxq2==(74689,389,5)
    print('deficient (q1,a) prefixes',rows,'largest exact q2 upper endpoint',maxq2)
    print('c=1 exponent shape groups extending above 300m',len(alltail),alltail)
    print('c>=2 full count',sum(repeated.values()),'largest q3 primality checked',max_seen_q)
    print('terminal primes above 300m before final primitivity',len(wide),wide)
    print('c>=2 final cases above 300m',len(farband),farband)
    print('all repeated terminal exponents',dict(sorted(repeated.items())))


if __name__=='__main__':
    main()
