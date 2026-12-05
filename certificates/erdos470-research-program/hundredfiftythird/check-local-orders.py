from fractions import Fraction as F
from math import gcd,lcm
A=8633
W=[2,3,4,6,8,12,89,97,A,2*A]
M=lcm(89,97,*[w*(2 if w%2==0 else 1) for w in W])
P=[p for p in range(1,M) if gcd(p,M)==1]
S0={r*r%89 for r in range(1,89)}
S1={r*r%97 for r in range(1,97)}
count={}
for w in W:
    val=0
    order_count=sum(gcd(i,w)==1 for i in range(1,w))
    for p in P:
        if p%w!=1:continue
        s=1 if ((p%89 in S0)==(p%97 in S1)) else -1
        if w%2==0 and ((p-1)//w)%2:s=-s
        if s==-1:val+=order_count
    count[w]=F(val,len(P))
    assert count[w]==(0 if w%2 and w%A==0 else F(1,2))
assert 1+sum(count[w] for w in [2,3,6])==F(5,2)
assert 1+sum(count[w] for w in [2,3,4,6,12])==F(7,2)
print('reduced CRT class count',len(P),'over',M)
print('fixed-index forbidden-root means',[(w,str(count[w])) for w in W])
