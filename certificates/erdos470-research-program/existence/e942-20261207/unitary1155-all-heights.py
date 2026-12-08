from math import gcd, isqrt, prod

blocks=[631,967,997,1051,1237,100003]
H=317**4*prod(blocks)
A=104*sum(317**i for i in range(5))*prod(x+1 for x in blocks)
B=105*H
d=B-A
C=157

def primes_upto(n):
    a=bytearray(b'\1')*(n+1); a[0:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if a[i]: a[i*i:n+1:i]=b'\0'*(((n-i*i)//i)+1)
    return [i for i in range(n+1) if a[i]]

def sig(p,a): return sum(p**i for i in range(a+1))
def fresh(x): return x>942 and H%x != 0
def prime(n): return n>=2 and all(n%q for q in range(2,isqrt(n)+1))

assert 978*d < A < 979*d and 1958*d < d+2*A < 1959*d
small=[p for p in primes_upto(1958) if fresh(p)]
target=[]; low_tests=0; tail_intervals=0; low_integral=0
for p in small:
    if d*p <= A: continue
    E=d*(p-1)-A
    assert E>0  # the only integer in the zero/negative strip is 979, composite
    for a in (1,2,3):
        s=sig(p,a); F=B*p**a-A*s; N=A*s-C
        if F<=0 or s%3 != 1: continue
        low_tests+=1
        r,rem=divmod(N,F)
        if not rem:
            low_integral+=1
            if r>p and prime(r) and fresh(r) and gcd(r+1,105*157)==1: target.append((p,a,r))
    s=sig(p,4); F=B*p**4-A*s; N=A*s-C
    assert F>0 and N>0
    # For a>=4, r_4 <= r_a < A*p/E. Count all integer r in that closed/open interval.
    lo=(N+F-1)//F; hi=(A*p-1)//E
    if hi>=lo: tail_intervals+=hi-lo+1
assert tail_intervals==0

rs=[r for r in small if r%3==1 and gcd(r+1,105*157)==1 and d*r>A]
maxp=max((B*r-1)//(d*r-A) for r in rs)
ps=primes_upto(maxp)
tested=divides=power=0
divisor_pairs=[]
for r in rs:
    bound=(B*r-1)//(d*r-A)
    for p in ps:
        if p<=r: continue
        if p>bound: break
        if not fresh(p): continue
        tested+=1
        if (A*(r+1)-C)%p: continue
        divides+=1
        divisor_pairs.append((p,r))
        coef=B*r*(p-1)-A*p*(r+1)
        rhs=-C*(p-1)-A*(r+1)
        assert coef<0
        if rhs%coef: continue
        t=rhs//coef
        if t<=1: continue
        a=0
        while t%p==0: t//=p; a+=1
        if t==1:
            power+=1
            if A*sig(p,a)*(r+1)==B*p**a*r+C: target.append((p,a,r))
print('p-small: bounded height tests',low_tests,'integral quotients',low_integral,'tail integer candidates',tail_intervals)
print('r-small: r count',len(rs),'max p',maxp,'prime pairs',tested,'divisibility survivors',divides,'power survivors',power)
print('divisibility pairs:', divisor_pairs)
print('solutions',target)
assert not target

for p,a,r in [(1013,4,1033),(1019,5,1009)]:
    s=sig(p,a); shift=A*s*(r+1)-B*p**a*r
    assert shift>0 and p!=r and prime(p) and prime(r) and fresh(p) and fresh(r)
    f=B*p**a-A*s
    assert f*r==A*s-shift and (A*(r+1)-shift)%p==0
    coef=B*r*(p-1)-A*p*(r+1)
    rhs=-shift*(p-1)-A*(r+1)
    assert coef*p**a==rhs
    print('planted p,a,r,shift:',p,a,r,shift)
