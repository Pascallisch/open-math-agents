"""Validate sum_size_test against brute force on random small instances and the planted control."""
import random
from p15lib import *
from gmpy2 import mpz
random.seed(470)
# planted control from Terra replay: A=967,B=1385,t=5,a=2 -> r,s=11,17
o=sum_size_test(967*31,1385*25); print('planted',o['status'],o['sols'],'ncand',o['ncand'])
assert (11,17) in o['sols']
bad=0;found=0;n=0;multi=0
for it in range(20000):
    C=random.randrange(160,4000); D=C+random.randrange(1,400)
    o=sum_size_test(C,D)
    d=D-C;K=C*D-157*d
    brute=[]
    r=C//d+1
    while (d*r-C)**2<=K:
        w=d*r-C; num=C*(r+1)-157
        if num%w==0:
            s=num//w
            if s>=r: brute.append((r,s))
        r+=1
    got=sorted(o.get('sols') or [])
    n+=1; found+=len(brute); multi+= (o.get('ncand',0) or 0)>1
    if sorted(brute)!=got and o['status']!='unresolved': bad+=1; print('MISMATCH',C,D,brute,got,o['status'])
print('instances',n,'brute solutions',found,'mismatches',bad,'multi-candidate windows',multi)
