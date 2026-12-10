# Stage A: numba sieve; candidates = odd deficient A<=N, odd prime r|A, E=u-r*D>2, gcd(A,sigma A)>1
import sys, numpy as np, numba as nb, time, json
N=int(sys.argv[1]); out=sys.argv[2]
@nb.njit(cache=True)
def sig_spf(N):
    s=np.zeros(N+1,np.int64); spf=np.zeros(N+1,np.int64)
    for d in range(1,N+1):
        for m in range(d,N+1,d): s[m]+=d
    for p in range(2,N+1):
        if spf[p]==0:
            for m in range(p,N+1,p):
                if spf[m]==0: spf[m]=p
    return s,spf
@nb.njit(cache=True)
def gcd(a,b):
    while b: a,b=b,a%b
    return a
@nb.njit(cache=True)
def cands(N,s,spf):
    res=[]
    for A in range(3,N+1,2):
        sA=s[A]
        if sA>=2*A: continue
        g=gcd(A,sA)
        if g==1: continue
        D=2*A-sA
        x=A
        while x>1:
            r=spf[x]; a=0; pa=1
            while x%r==0: x//=r; a+=1; pa*=r
            C=A//pa; u=s[C]
            E=u-r*D
            if E>2: res.append((A,r,a,C,u,D,E,g))
    return res
t=time.time(); s,spf=sig_spf(N); t1=time.time()
R=cands(N,s,spf); t2=time.time()
with open(out,'w') as f:
    for row in R: f.write(' '.join(map(str,row))+'\n')
print(f"N={N} sieve {t1-t:.1f}s cands {len(R)} in {t2-t1:.1f}s")
