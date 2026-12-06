# Sum of Montgomery-Vaughan block bounds 2/J(sqrt y) over dyadic blocks [y,2y], y = 2e6 * 2^k,
# while sqrt(y) <= Qmax; J computed exactly as in jsieve.py.
import math, sys
from array import array
from math import gcd, isqrt
B = 9*313*17047**4*2159636974787**2
Q = int(sys.argv[1])
spf = array('i',[0])*(Q+1); primes=[]
for i in range(2,Q+1):
    if spf[i]==0:
        spf[i]=i; primes.append(i)
        if i*i<=Q:
            for j in range(i*i,Q+1,i):
                if spf[j]==0: spf[j]=i
def omega(l):
    if l==313: return 2
    if l%626==1:
        a=4*pow(B,-1,l)%l
        if pow(a,(l-1)//gcd(312,l-1),l)!=1: return 313
    return 1
g={l:omega(l)/(l-omega(l)) for l in primes}
f=array('d',[0.0])*(Q+1); f[1]=1.0; Jc=array('d',[0.0])*(Q+1); Jc[1]=1.0
for n in range(2,Q+1):
    l=spf[n]; m=n//l
    f[n]=0.0 if m%l==0 else f[m]*g[l]; Jc[n]=Jc[n-1]+f[n]
y=2*10**6; tot=0.0; k=0
while isqrt(y)<=Q:
    b=2/Jc[isqrt(y)]; tot+=b; k+=1
    y*=2
print('dyadic blocks from 2e6 up to %.3g: %d, sum of large-sieve block bounds = %.3f (target to beat: 0.322)' % (y, k, tot))
# ideal-sieve heuristic tail using the observed calibration survival(L)=0.531*(ln L/18.42)^-0.577 at level L=sqrt(p)
c=0.531*18.42**0.577; a=0.577; u0=math.log(2e6)
print('ideal level-sqrt(p) sieve heuristic tail beyond 2e6: %.3f' % (c*2**a*u0**(-a)/a))
print('factor depth L needed to bring [71,2e6] mass 0.6231 down to 0.322 (power-law fit): 10^%.1f' % (18.42*(0.6231/0.322)**(1/a)/math.log(10)))
