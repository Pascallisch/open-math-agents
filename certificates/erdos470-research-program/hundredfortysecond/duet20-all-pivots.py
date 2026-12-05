"""Extend the signed first-row scan to every eligible fresh p, not just p≤L."""
from bisect import bisect_right
from math import gcd,isqrt,prod

def divisors(M):
    ds=[]
    for d in range(1,isqrt(M)+1):
        if M%d==0:
            ds.append(d)
            if d*d!=M:ds.append(M//d)
    return sorted(ds)

limit=18000
prime=bytearray(b'\x01')*(limit+1);prime[:2]=b'\x00\x00'
for p in range(2,isqrt(limit)+1):
    if prime[p]:prime[p*p::p]=bytes((limit-p*p)//p+1)
ps=[p for p in range(3,limit+1) if prime[p]]
count=0; eligible=0; capped=0; deficient_cores=0; best=None; lower_failures=[]
for M in range(15,3000,2):
    ds=divisors(M);s=sum(ds[:-1]);g=M-s
    if s<20 or g<=0:continue
    A=1
    for d in ds[:-1]:A|=A<<d
    holes=((1<<(s+1))-1)^A
    if A&3!=3 or holes & (holes<<1) or holes & (holes<<2):continue
    H={h for h in range(s//2+1) if holes>>h&1};F=max(H,default=-1)+1;L=s-2*F+1
    if L<3 or not H:continue
    deficient_cores+=1
    for p in ps:
        if p>g+2*max(H):break
        if M%p==0:continue
        for h in sorted(H):
            if 2*p<=s-h or not (0<p-h<g or p-h-g in H):continue
            n=p+s-h;count+=1
            d=gcd(M,M+s)
            if n%d or (n%2 and isqrt(M)**2!=M):continue
            eligible+=1
            if p<=L:capped+=1
            i=bisect_right(ps,n); qs=ps[i:i+15]; assert len(qs)==15
            x=(M+s)*p; y=2*M*(p-1)
            for k,q in enumerate(qs,1):
                x*=q;y*=q-1
                if x>y:
                    if k<15:lower_failures.append((M,p,h,n,k))
                    instance=(M,p,h,n,k)
                    best=instance if best is None else min(best,instance)
                    break
assert deficient_cores==36 and count==4588 and eligible==990 and capped==0
assert not lower_failures and best==(135,41,26,120,15)
print('deficient separated cores',deficient_cores,'individual pivot-hole certificates',count)
print('passes core gcd and square parity',eligible,'of which in original p<=L cap',capped)
print('saturation: none can cross with <=14 fresh primes above n; first optimistic crossing',best)
