"""Construct exact positive controls by solving the terminal equation for U."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bounded_sum import terminal
from bounded_n import iroot
from cofactor import P
count=0
for j,p in enumerate(P[:20]):
    for q in P[j+1:j+12]:
        n=p*q;t=p+q+1;g=gcd(n,t)
        if 10%g:continue
        u=(10//g)*pow(t//g,-1,n//g)%(n//g)+n
        d=(u*t-10)//n
        answers=set(terminal(u,d,13,n,Counter()))
        assert (p,q) in answers
        count+=1
for n in range(1,1000):
    for r in range(1,14):
        w=iroot(n,r);assert w**r<=n<(w+1)**r
print('Positive terminal pairs recovered:',count)
print('Integer-root boundary tests passed:',999*13)

# Recover known products from divisor and successor-divisor conditions.
import bounded_n
from itertools import combinations
from math import prod
old=bounded_n.finish
support_controls=0
for r in range(2,7):
    for ps in combinations(P[:10],r):
        m=prod(ps);sig=prod(p+1 for p in ps)
        if gcd(m,sig)!=1 or sig%25==0:continue
        answers=[]
        bounded_n.finish=lambda found,x,c:answers.append(tuple(found))
        bounded_n.known((),1,1,r,25,m,sig,Counter())
        assert answers==[ps]
        assert (sig-2**(r-1)*(m+1))%(9*2**r)==0
        support_controls+=1
bounded_n.finish=old
print('Positive known-product supports recovered:',support_controls)
