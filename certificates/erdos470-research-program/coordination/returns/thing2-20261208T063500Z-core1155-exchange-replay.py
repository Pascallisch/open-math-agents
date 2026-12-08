# Signed: Thing 2. Python 3 standard library.
from math import prod,isqrt
from itertools import product
C=1155;D=[d for d in range(1,C) if C%d==0]
def sums(L):
 B=1
 for x in L:B|=B<<x
 return B
def has(B,i):return B>>i&1
assert [i for i in range(1150) if not has(sums(D),i)]==[2,1147]
assert all(has(sums(D[1:8]),i) for i in range(18,78))
assert all(has(sums(D[1:]),i) for i in range(18,1131))
P=(3,5,7,11,389,29917)
assert all(p>1 and all(p%d for d in range(2,isqrt(p)+1)) for p in P)
N=prod(P);S=prod(p+1 for p in P);E=S-2*N
assert (N,S,E)==(13441558515,26883118080,1050)
assert tuple(2*(N//p)-S//(p+1) for p in P)==(2240259490,896103726,480055530,203659890,177198,30)
A=[1,389,5,385,105,165]; assert sum(A)==E and len(set(A))==6 and all(N%d==0 and d<N for d in A)
D=sorted(prod(p**k for p,k in zip(P,ex)) for ex in product(range(2),repeat=6))
for p,hit in ((5,True),(11,True),(389,False)):
 norm=[d//3 for d in D if d<N and d%3==0 and d<=E]
 norm += [d*(p+1)//3 for d in D if d%3 and d%p and d*(p+1)<=E]
 assert bool(has(sums(norm),E//3))==hit
assert 2*389<=1144 and 2*29917<=1146*390-2
print('core gaps 2 and 1147, reserved-1 interval [18,1130], exact E=1050 physical repair and canonical-grid statuses checked')
