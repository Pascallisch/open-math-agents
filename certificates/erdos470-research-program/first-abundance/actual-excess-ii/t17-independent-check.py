from math import gcd
from sympy import divisors, divisor_sigma, factorint, isprime
K=3003**2; D=819; x,y,z=64591,67843,65839
N=K*x*y*z; E=11424366954
assert all(isprime(p) for p in (x,y,z))
assert divisor_sigma(K)==18035199 and 2*K-divisor_sigma(K)==D
assert divisor_sigma(N)-2*N==E
assert all(2*(N//p)>divisor_sigma(N//p) for p in factorint(N))
ds=list(map(int,divisors(K))); assert len(ds)==81
R=[1]
for v in ds:R.append(R[-1] | (R[-1]<<v))
raw=R[-1].to_bytes((int(divisor_sigma(K))//8)+1,'little')
def attained(t):return bool((raw[t//8]>>(t%8))&1)
assert all(attained(D*j) for j in range(22022))
def witness(t):
 assert attained(t)
 out=[]
 for i in range(len(ds),0,-1):
  if (R[i-1]>>t)&1:continue
  out.append(ds[i-1]);t-=ds[i-1]
 assert t==0
 return sorted(out)
a=witness(168212);b=witness(D*15013)
assert sum(a)==168212 and sum(b)==D*15013
coins=b+[x]+[y*v for v in a]
assert len(coins)==len(set(coins)) and all(0<v<N and N%v==0 for v in coins) and sum(coins)==E
print('strict primitive N, E, core sigma:',N,E,divisor_sigma(K))
print('unit digits checked:',22022,'matched gcd:',gcd(x+y,D))
print('y row core digits:',a)
print('unit row digits:',b)
print('physical witness length:',len(coins))
for h in (x*y,x*z,y*z):
 lo=max(1,(E-h-D*22021+x+y-1)//(x+y)); hi=(E-h)//(x+y)
 residue=((E-h)*pow(x+y,-1,D))%D
 first=lo+(residue-lo)%D
 assert first>hi and E//h==2 and not attained(2)
 print('reserve/window/residue/first:',h,lo,hi,residue,first)
for h,b,j in ((x*y,103621,15013),(x*z,105535,14511),(y*z,102373,15013)):
 B=witness(b); J=witness(D*j)
 coins=J+[x]+[y*v for v in B]+[h]
 assert len(coins)==len(set(coins)) and sum(coins)==E
 assert all(0<v<N and N%v==0 for v in coins)
 print('same-reserve physical repair:',h,'b=',b,'j=',j,'length=',len(coins))
