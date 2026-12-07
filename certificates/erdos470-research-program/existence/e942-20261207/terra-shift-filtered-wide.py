"""Independent exact interval enclosure for the shifted equation, five new bases.
No residue screens. Common method: monotone sigma(p^a)/p^a intervals.
"""
from math import isqrt,prod,gcd
from collections import Counter
import json

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
G=317**4*631
B=104*sum(317**i for i in range(5))*632
C=105*G
SCALE=10**10
MOD=105*317*631
P=B*SCALE*947**4;D=(C*SCALE-B)*946**4-P
assert D>0
cap=1+P//D
primes=[p for p in range(943,cap+1) if prime(p)]
assert cap==1666 and len(primes)==101
stats=Counter();open_boxes=[]
# Target index lies strictly between lower=(C-1/U)/B and C/B.
# Since U >= 947^5, C - 1/947^5 is a valid uniform lower target.
M=947**5
# Rationals n/d; strict comparisons to C/B and (C*M-1)/(B*M).
best={'low':None,'high':None}
def record(kind,num,den):
 old=best[kind]
 if old is None or num*old[1]<old[0]*den:best[kind]=(num,den)
def low_reaches(n,d):
 if B*SCALE*n < (C*SCALE+B)*d:return True
 record('low',B*n-C*d,d);return False
def upper_reaches(n,d):
 if B*SCALE*n > (C*SCALE-B)*d:return True
 record('high',C*d-B*n,d);return False

def box_search(support,i,lo_n,lo_d,hi_n,hi_d,heights):
 stats['box_nodes']+=1
 for p in support[i:]:
  lo_n*=p+1;lo_d*=p;hi_n*=p;hi_d*=p-1
 if not low_reaches(lo_n,lo_d):
  stats['box_pruned_low']+=1;return
 if not upper_reaches(hi_n,hi_d):
  stats['box_pruned_high']+=1;return
 # Remove optimistic tail factors before branching.
 for p in support[i:]:
  lo_n//=p+1;lo_d//=p;hi_n//=p;hi_d//=p-1
 if i==5:
  open_boxes.append((support,heights))
  if B*lo_n>=C*lo_d:
   record('low',B*lo_n-C*lo_d,lo_d)
  elif B*hi_n<=C*hi_d:
   record('high',C*hi_d-B*hi_n,hi_d)
  else:
   stats['straddling_boxes']+=1
  stats['open_boxes']+=1;return
 p=support[i]
 for a in range(1,6):
  z=p**a;sig=sum(p**k for k in range(a+1))
  if a<5 and gcd(sig,MOD)!=1:
   stats['finite_output_rejected']+=1;continue
  # a=5 denotes every height >=5; saturation is strict upper bound.
  hn,hd=(p,p-1) if a==5 else (sig,z)
  box_search(support,i+1,lo_n*sig,lo_d*z,hi_n*hn,hi_d*hd,heights+(a,))

def support_search(start,selected,lo_n,lo_d,hi_n,hi_d):
 stats['support_nodes']+=1
 m=5-len(selected)
 if len(primes)-start<m:return
 # optimistic max uses the smallest remaining primes
 upper_n=hi_n*prod(primes[j] for j in range(start,start+m))
 upper_d=hi_d*prod(primes[j]-1 for j in range(start,start+m))
 if not upper_reaches(upper_n,upper_d):
  stats['support_pruned_high']+=1;return
 # optimistic min uses the largest remaining primes
 lower_n=lo_n*prod(p+1 for p in primes[-m:]) if m else lo_n
 lower_d=lo_d*prod(primes[-m:]) if m else lo_d
 if not low_reaches(lower_n,lower_d):
  stats['support_pruned_low']+=1;return
 if m==0:
  stats['surviving_supports']+=1
  box_search(selected,0,1,1,1,1,())
  return
 for i in range(start,len(primes)-m+1):
  p=primes[i]
  support_search(i+1,selected+(p,),lo_n*(p+1),lo_d*p,hi_n*p,hi_d*(p-1))
support_search(0,(),1,1,1,1)
print(json.dumps({'cap':cap,'prime_count':len(primes),'M':M,
 'stats':dict(sorted(stats.items())),'open_boxes':open_boxes,'gap':best},indent=2))
