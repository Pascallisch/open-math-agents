from fractions import Fraction
from sympy import divisor_sigma, divisors, isprime
H=3*5*7*17*31;S=int(divisor_sigma(H));d=2*H-S
assert (H,S,d)==(55335,110592,78)
allowed=sorted({2**a*3**b-1 for a in range(1,15) for b in range(10) if 2**a*3**b-1<4374 and isprime(2**a*3**b-1) and H%(2**a*3**b-1)})
assert [p for p in allowed if p>=1418][:2]==[2591,4373]
assert Fraction(S,H)*Fraction(2592,2591)*Fraction(4374,4373)<2
for p in allowed:
 if d*p>=S:continue
 N=H*p;E=S-d*p;ds=[int(x) for x in divisors(N) if x<=E];bits=1;hist=[];mask=(1<<(E+1))-1
 for x in ds:hist.append(bits);bits=(bits|(bits<<x))&mask
 assert (bits>>E)&1
 t=E;out=[]
 for x,b in zip(ds[::-1],hist[::-1]):
  if t>=x and (b>>(t-x))&1:out.append(x);t-=x
 assert not t and sum(out)==E and len(set(out))==len(out) and all(N%x==0 and x<N for x in out)
 print(p,N,E,out)
