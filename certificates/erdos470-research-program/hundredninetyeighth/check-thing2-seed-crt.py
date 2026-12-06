"""Independent exact check of the seed-only complementary-factor sieve."""
from math import gcd,isqrt,lcm
from pathlib import Path
from json import loads
K=10**24
limit=isqrt(isqrt(K//6))
isp=bytearray(b'\1')*(limit+1)
isp[:2]=b'\0\0'
for p in range(2,isqrt(limit)+1):
    if isp[p]:
        isp[p*p::p]=b'\0'*((limit-p*p)//p+1)
P=[j for j in range(11,limit+1,2) if j!=13 and isp[j]]
visits=0
output={}
for a in range(2,32,2):
    F=105*13**a
    if F>K:break
    J=F//3
    sF=208*13**a-16
    for e in range(2,20):
        if 6*11**(2*e)>=K:break
        L=(lcm(sF,256) if e%2==0 else sF)//12
        g=gcd(L,J)
        positive_correction=0
        last=0
        count=0
        for p in P:
            X=p**e
            if 6*X*X>K or F*X>K:break
            visits+=1
            S=(p*X-1)//(p-1)
            if gcd(p,L)>1:continue
            # Solve B-divisibility progression before imposing F | V.
            cap=(K//X-3*p)//(6*S)
            r=(-(p-1)//2*pow(X,-1,L))%L
            first=r or L
            if first%p==0:first+=L
            if first>cap:continue
            positive_correction+=1
            if gcd(S,J)>1:continue
            # Merge in the opposite direction from the published Node program.
            t=(-p*pow(2*S,-1,J))%J
            if (r-t)%g:continue
            offset=((r-t)//g*pow(J//g,-1,L//g))%(L//g)
            period=lcm(L,J)
            u=(t+J*offset) or period
            if u%p==0:u+=period
            if u>cap:continue
            V=3*p+6*u*S
            B=6*(p-1)+12*u*X
            assert V%F==0 and B%(12*L)==0 and X*V<=K and 2*X*V-B*S==6
            count+=1; last=p
        if count:output[a,e]=(positive_correction,count,last)
ref=loads((Path(__file__).parent/'incoming/thing2/decoded/rank13-complementary-factor-sieve.out').read_text())
assert visits==ref['visited']==239069
expected={(z['a'],z['exponent']):(z['previous'],z['combined'],z['largest']) for z in ref['survivingRows']}
assert output==expected
print(visits)
for key,val in output.items():print(*key,*val)
