# Large-sieve denominator J(Q) for fresh inputs of the 312-power seed at D=8.
# Excluded classes for an input prime p > Q: 0 mod every l; 1 mod 313; the 312 classes of
# order 313 mod every "bad" l = 1 mod 626 (4/B not a 312th power).  J(Q)=sum over
# squarefree q<=Q of prod omega(l)/(l-omega(l)).  Montgomery-Vaughan: #S cap [y,2y] <= 2y/J(sqrt y),
# so the admissible mass on [y,2y] is at most 2/J(sqrt y).
import sys, math
from array import array
from math import gcd
B = 9*313*17047**4*2159636974787**2
Q = int(sys.argv[1])
spf = array('i', [0])*(Q+1)
primes=[]
for i in range(2, Q+1):
    if spf[i]==0:
        spf[i]=i; primes.append(i)
        if i*i<=Q:
            for j in range(i*i, Q+1, i):
                if spf[j]==0: spf[j]=i
def omega(l):
    if l==313: return 2
    if l%626==1:
        a=4*pow(B,-1,l)%l
        if pow(a,(l-1)//gcd(312,l-1),l)!=1: return 313
    return 1
g = {l: omega(l)/(l-omega(l)) for l in primes}
f = array('d',[0.0])*(Q+1); f[1]=1.0
J=1.0; marks=[10**k for k in range(3,9)]+[Q]; out=[]
for n in range(2,Q+1):
    l=spf[n]; m=n//l
    f[n] = 0.0 if m%l==0 else f[m]*g[l]
    J+=f[n]
    if n in marks: out.append((n,J))
for n,Jv in out:
    print('Q=%-9d J=%.4f  2/J=%.4f   ln Q=%.3f  J/(lnQ)^1.577=%.4f' % (n,Jv,2/Jv,math.log(n),Jv/math.log(n)**1.577))
