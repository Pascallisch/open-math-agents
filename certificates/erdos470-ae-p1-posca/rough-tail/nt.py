def divisors(n):
    ds=[]; i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i!=n//i: ds.append(n//i)
        i+=1
    return sorted(ds)
def sigma(n): return sum(divisors(n))
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def primerange(a,b): return [p for p in range(max(a,2),b) if isprime(p)]
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
from math import gcd
