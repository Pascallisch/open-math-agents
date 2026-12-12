import sys
sys.setrecursionlimit(10000)
def sieve_sigma(n):
    sig=[0]*(n+1); spf=list(range(n+1))
    for i in range(2,n+1):
        if spf[i]==i:
            for j in range(i*i,n+1,i):
                if spf[j]==j: spf[j]=i
    sig[1]=1
    for m in range(2,n+1):
        p=spf[m]; q=m; pk=1; s=1
        while q%p==0:
            q//=p; pk*=p; s+=pk
        sig[m]=s*sig[q]
    return sig,spf
def omega(m,spf):
    c=0
    while m>1:
        p=spf[m]; c+=1
        while m%p==0: m//=p
    return c
def divisors(m):
    ds=[]
    i=1
    while i*i<=m:
        if m%i==0:
            ds.append(i)
            if i*i!=m: ds.append(m//i)
        i+=1
    return sorted(ds)
def subset_sums(ds,cap):
    """bitset of achievable subset sums <= cap"""
    bits=1
    mask=(1<<(cap+1))-1
    for d in ds:
        if d>cap: continue
        bits|=(bits<<d)
        bits&=mask
    return bits
