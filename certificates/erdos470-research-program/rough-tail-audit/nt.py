"""Exact number theory helpers (pure python ints)."""
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def sigma(n):
    s=1
    for p,a in factor(n).items(): s*=(p**(a+1)-1)//(p-1)
    return s
def divisors(n):
    ds=[1]
    for p,a in factor(n).items():
        ds=[d*p**k for d in ds for k in range(a+1)]
    return sorted(ds)
def spf_sieve(N):
    spf=list(range(N+1))
    for i in range(2,int(N**.5)+1):
        if spf[i]==i:
            for j in range(i*i,N+1,i):
                if spf[j]==j: spf[j]=i
    return spf
def sigma_sieve(N):
    """sigma[0..N] via divisor-sum sieve (exact ints)."""
    s=[0]*(N+1)
    for d in range(1,N+1):
        for k in range(d,N+1,d): s[k]+=d
    return s
def bank_holes(m, T):
    """holes of the proper-divisor subset-sum bank of m within [0,T], as a list."""
    bits=1
    for d in divisors(m):
        if d<m: bits |= bits<<d
    return [x for x in range(T+1) if not (bits>>x)&1]
