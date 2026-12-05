"""Only the disjoint K=1 mod 4 but K!=1 mod 12 slice through 2,000,000."""
from array import array
from math import isqrt
from sympy import divisors,factorint
LIMIT=2_000_000
# idx i denotes odd n=2i+1. Every odd divisor contributes to odd multiples.
size=(LIMIT+1)//2
sig=array('I',[0])*size
for d in range(1,LIMIT+1,2):
 for n in range(d,LIMIT+1,2*d):sig[n//2]+=d
candidates=[]
for i in range(1,size):
 W=2*i+1;S=sig[i];D=2*W-S
 if D<10 or D%4!=2:continue
 h=D//2
 if W%h:continue
 K=W//h
 if K%4!=1 or K%12==1 or W<=max(200*h,2*h*h):continue
 candidates.append((W,h,K,S))
print('arithmetic candidates:',len(candidates),flush=True)
accepted=[]
for W,h,K,S in candidates:
 proper=[int(d) for d in divisors(W) if d<W]; s=S-W
 assert sum(proper)==s
 bits=1
 for d in proper:bits|=bits<<d
 missing=((1<<(s+1))-1)^bits
 if missing & (missing>>1):continue
 mask=((1<<(s-h+1))-1)^((1<<h)-1)
 if missing&mask:continue
 # F is one more than the highest missing value in the lower half.
 low=missing&((1<<(s//2+1))-1)
 F=low.bit_length()
 assert F<=h
 accepted.append((W,h,K,F,tuple(sorted(factorint(W).items()))))
 print('seed W,h,K,g,factors:',accepted[-1],flush=True)
print('certified seeds:',len(accepted),flush=True)
