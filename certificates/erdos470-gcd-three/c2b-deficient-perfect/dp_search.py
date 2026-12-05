# Odd deficient-perfect squares y=z^2, z<=Z odd: g=2y-sigma(y)>0, g|y.
import numpy as np, sys
Z=int(sys.argv[1])
n=(Z+1)//2                       # index i <-> z=2i+1
sig=np.ones(n,dtype=np.int64)
# primes up to Z
s=np.ones(Z+1,dtype=bool); s[:2]=False; s[4::2]=False
for p in range(3,int(Z**0.5)+1,2):
    if s[p]: s[p*p::2*p]=False
primes=np.nonzero(s)[0]; primes=primes[primes>2]
def S(p,e): return (p**(e+1)-1)//(p-1)
for p in primes.tolist():
    pk=p; k=1
    while pk<=Z:
        st=(pk-1)//2
        if k==1: sig[st::pk]*=S(p,2)
        else: sig[st::pk]=sig[st::pk]//S(p,2*k-2)*S(p,2*k)
        pk*=p; k+=1
z=2*np.arange(n,dtype=np.int64)+1
y=z*z; g=2*y-sig
m=(g>0)
idx=np.nonzero(m)[0]
hit=idx[(y[idx]%g[idx])==0]
for i in hit.tolist():
    print(int(z[i]),int(y[i]),int(g[i]),int(y[i]//g[i]))
