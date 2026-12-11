# Odd deficient m <= N with small deficiency D=2m-sigma(m) (D<=DMAX) and T=sigma(m)-m>=10; test two-hole bank exactly.
import numpy as np, sys
from math import gcd
N=int(sys.argv[1]); DMAX=int(sys.argv[2])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2):
    s[d::2*d]+=d          # odd multiples of odd d
idx=np.arange(N+1,dtype=np.int64)
D=2*idx-s
sel=[m for m in range(1,N+1,2) if 1<=D[m]<=DMAX and s[m]-m>=10]
print('odd m<=',N,'with 1<=D<=',DMAX,'and T>=10:',len(sel))
def divs(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return sorted(ds)
for m in sel:
    S=int(s[m]);T=S-m;dd=2*m-S
    B=1
    for x in divs(m)[:-1]: B|=B<<x
    Z=(~B)&((1<<(T+1))-1);h=[]
    while Z and len(h)<10:
        lb=Z&(-Z);h.append(lb.bit_length()-1);Z^=lb
    print(m,'S',S,'T',T,'D',dd,'gcd(m,S)',gcd(m,S),'8|S',S%8==0,'two_hole',h==[2,T-2],'first holes',h)
