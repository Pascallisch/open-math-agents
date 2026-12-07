# planted test: build N = x*y with x = d*r0 - C, check recovery
import random, time
from gmpy2 import mpz, next_prime
from hg import hg_interval
random.seed(1)
d=int(next_prime(10**38)); C=random.randrange(10**60,10**61)
r0=random.randrange(10**40,2*10**40); x=d*r0-C
y=int(next_prime(random.randrange(10**72,10**73)))*7
N=x*y
for m,t in ((6,6),(8,8),(10,10)):
    t0=time.time()
    res,info=hg_interval(N,d,C,r0-10**12,r0+10**12,x//2,m,t)
    print(m,t,res,info,round(time.time()-t0,2),'planted r0 found:',res is not None and r0 in res)
print('log10 N',len(str(N)),'log10 x',len(str(x)),'log10 d',len(str(d)))
