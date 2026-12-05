import math,json,sys
limit=160000;isprime=bytearray(b'\1')*(limit+1);isprime[0:2]=b'\0\0'
for p in range(2,math.isqrt(limit)+1):
 if isprime[p]:isprime[p*p:limit+1:p]=b'\0'*(((limit-p*p)//p)+1)
elig=[p for p in range(7,limit+1,3) if isprime[p]]
used=set();pairs=[]
for s in elig:
 if s>2000:break
 if s in used:continue
 for r in elig:
  if r>=s:break
  if r not in used and (s+1)%r==0:
   pairs.append((r,s));used.update((r,s));break
excluded={s for r,s in pairs};available=[p for p in elig if p not in excluded]
num=den=1;thresholds={}
for k,p in enumerate(available,1):
 num*=p+1;den*=p
 for name,a,b in [('17/12',17,12),('2',2,1)]:
  if name not in thresholds and b*num>a*den:thresholds[name]=(k,p)
 if len(thresholds)==2:break
assert len(thresholds)==2
# Recheck the two threshold products in independent fixed-point intervals, rounded outward.
scale=10**50
for name,a,b in [('17/12',17,12),('2',2,1)]:
 k,last=thresholds[name];lo=hi=scale;prevlo=prevhi=None
 for i,p in enumerate(available[:k],1):
  if i==k:prevlo,prevhi=lo,hi
  lo=lo*(p+1)//p;hi=(hi*(p+1)+p-1)//p
 assert prevhi*b<=scale*a and lo*b>scale*a
 print(name,'count',k,'last',last,'fixed-point proves previous below and current above')
print('pairs count',len(pairs),'pair list',pairs)
print('candidate ceiling',limit,'last candidate computed',available[k-1])
