from fractions import Fraction
from itertools import combinations
from math import isqrt,prod
import json

def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
small=[p for p in range(7,98,2) if prime(p)];tail=[p for p in range(101,2000,2) if prime(p)]
for R in (9,10):
 stats={'rank':R,'small_subsets':0,'compatible_subsets':0,'max':None,'top':[]}
 for size in range(0,min(R-4,len(small))+1):
  rem=R-1-size
  for S in combinations(small,size):
   stats['small_subsets']+=1
   if any((q+1)%p==0 for i,p in enumerate(S) for q in S[i+1:]):continue
   stats['compatible_subsets']+=1
   base=Fraction(4,3)*prod((Fraction(p+1,p) for p in S),start=Fraction(1));minus=sum(p%3==2 for p in S)
   plus=[];neg=[]
   for q in tail:
    if all((q+1)%p for p in S):
     if q%3==1 and len(plus)<rem:plus.append(q)
     elif q%3==2 and len(neg)<rem:neg.append(q)
    if len(plus)==len(neg)==rem:break
   if min(len(plus),len(neg))<rem:raise RuntimeError('tail ceiling')
   for nminus in range(rem+1):
    if minus+nminus<3 or (minus+nminus)%2!=1:continue
    extra=sorted(neg[:nminus]+plus[:rem-nminus]);I=base*prod((Fraction(q+1,q) for q in extra),start=Fraction(1))
    rec=(I,S,extra,minus+nminus)
    if stats['max'] is None or I>stats['max'][0]:stats['max']=rec
    if I>2:stats['top'].append(rec)
 M=stats.pop('max');top=stats.pop('top');print('rank',R,'small',stats['small_subsets'],'compatible',stats['compatible_subsets'],'upper',str(M[0]),'approx',float(M[0]),'support',[3]+list(M[1])+M[2],'minus',M[3],'relaxed hits',len(top))
 for I,S,extra,m in sorted(top,reverse=True)[:30]:print('hit',str(I),[3]+list(S)+extra,'minus',m)
