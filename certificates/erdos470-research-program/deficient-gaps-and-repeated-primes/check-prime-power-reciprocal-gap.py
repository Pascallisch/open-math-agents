"""Scaled integer sums for every deficient odd h through the requested endpoint."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt
import sys

end=int(sys.argv[1]) if len(sys.argv)>1 else 200000
ds=[[] for _ in range((end+1)//2)]
for q in range(1,end+1,2):
    for h in range(q,end+1,2*q):
        ds[h//2].append(q)
prime_power={}
p=3
while p<=end:
    if len(ds[p//2])==2:
        q=p
        while q<=end:
            prime_power[q]=p
            q*=p
    p+=2
counts=Counter()
largest={}
for divs in ds:
    h=divs[-1];S=sum(divs)
    if S>=2*h:continue
    early=0
    for k in divs:
        early+=h//k
        if k==1:continue
        typ=None
        if k in prime_power:
            typ='prime' if k==prime_power[k] else 'proper power'
        elif not k%3 and k//3 in prime_power and prime_power[k//3]>=7:
            typ='three times a prime power'
        if typ:
            counts[typ]+=1
            num=early+h//k
            assert num<2*h,(h,k,num)
            if typ not in largest or num*largest[typ][0]>h*largest[typ][2]:
                largest[typ]=h,k,num
for typ in sorted(counts):
    h,k,num=largest[typ]
    print(typ,counts[typ],'maximizer',(h,k),'value',Fraction(num,h))
