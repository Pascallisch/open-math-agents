"""Search for an explicit failure of the two-row repair after a deficient first attachment."""
from math import isqrt
from sys import argv
def ds(h):
    return sorted({v for i in range(1,isqrt(h)+1) if h%i==0 for v in (i,h//i)})
def sums(a,limit):
    b=1;mask=(1<<(limit+1))-1
    for x in a:
        if x<=limit:b|=(b<<x)&mask
    return b
M=int(argv[1]);S=[1]*(M+1)
for i in range(3,M+1,2):
    for n in range(i,M+1,2*i):S[n]+=i
prime=bytearray([1])*(2*M+2);prime[:2]=bytes(2)
for i in range(2,isqrt(2*M+1)+1):
    if prime[i]:prime[i*i::i]=bytes((2*M+1-i*i)//i+1)
found=0;count=0;primitive=0
for h in range(3,M+1,2):
    s=S[h];d=2*h-s
    if d<=0:continue
    q,rem=divmod(2*h,d)
    if rem==0 or q<3 or h%q==0 or not prime[q]:continue
    r=s-q*d;b=1
    while r<0:
        r=q*r+s;b+=1
    count+=1
    if r==0:continue
    if '--primitive' in argv:
        N=h*q**b
        # All proper divisors divide some N/r with prime r|N.
        if any(S[h//r0]*((q**(b+1)-1)//(q-1))>=2*(N//r0) for r0 in ds(h) if prime[r0]):continue
        primitive+=1
    ys=sums(ds(h),r)
    if ys>>r&1:continue
    ts=ys & ((1<<(r//q+1))-1)  # first crossing b>=2, so whole first two rows are proper
    while ts:
        bit=ts&-ts;t=bit.bit_length()-1
        if ys>>(r-q*t)&1:break
        ts-=bit
    if ts:continue
    print('two-row failure H, q, first positive exponent, excess',h,q,b,r,flush=True)
    found+=1
    if found==3:break
print('nontrivial first crossings inspected',count,'strictly primitive tested',primitive,'explicit failures',found)
