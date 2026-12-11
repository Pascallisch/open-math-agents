import numpy as np
class SPF:
    def __init__(s,N):
        s.N=N
        a=np.zeros(N+1,dtype=np.int32)
        for i in range(2,int(N**.5)+1):
            if a[i]==0:
                a[i*i::i]=np.where(a[i*i::i]==0,i,a[i*i::i])
        idx=np.nonzero(a==0)[0]; a[idx]=idx; a[0]=0;a[1]=1
        s.a=a
    def isprime(s,n): return n>=2 and s.a[n]==n
    def factor(s,n):
        f={}
        while n>1:
            p=int(s.a[n]); f[p]=f.get(p,0)+1; n//=p
        return f
    def divisors(s,n):
        ds=[1]
        for p,e in s.factor(n).items():
            ds=[d*p**k for d in ds for k in range(e+1)]
        return sorted(ds)
    def sigma(s,n): return sum(s.divisors(n))
    def primes_upto(s,x):
        x=min(x,s.N)
        return np.nonzero(s.a[:x+1]==np.arange(x+1,dtype=np.int32))[0][2:].tolist()
