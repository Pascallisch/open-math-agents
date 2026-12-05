"""Independent CRT, threshold and formal local control for E=42 terminal powers."""
from math import gcd,isqrt,prod
from sympy import factorint,divisor_sigma
P=(3,5,31);Q=(32,13)
valid=[];failures={}
for T in range(2,105,2):
 if gcd(T,3*5*7*31)>1:continue
 roots={m:[p for p in range(1,m) if gcd(p,m)==1 and (T*(p*p+p+1)-7*p)%m==0] for m in P}
 roots.update({m:[p for p in range(1,m) if gcd(p,m)==1 and (T*p*p-7*(p-1))%m==0] for m in Q})
 failures[T]=[m for m in P+Q if not roots[m]]
 if not failures[T]:valid.append(T)
assert len(failures)==23 and valid==[104]
print('T<104 qualifying cases:',len(failures)-1,'all fail; first passing T:',valid[0])
# Local formal solution: integer variables but S is not the divisor sum of U.
T=104;p=1270361
assert all(p%d for d in range(2,isqrt(p)+1))
A=T*(p*p+p+1)-7*p;B=T*p*p-7*(p-1)
assert A%465==0 and B%416==0
U=A//465;S=B//416
assert (U,S)==(360939996857,403454246204)
assert int(divisor_sigma(U))!=S and min(factorint(U))<43
print('formal T=104 local p,U,S:',p,U,S,'actual σ(U):',divisor_sigma(U))
U0=prod([43,67,73,103,127,151]);assert U0==415416757303
Ustar=47**2*prod([43,67,73,103,151]);assert Ustar==7225634778601
assert all(x>Ustar for x in (prod([43,67,73,103,127,151,157]),47**2*53**2*prod([43,67,73,103]),53**2*prod([43,67,73,103,127]),47**2*prod([43,67,73,103,127,151])))
assert pow(prod([43,67,73,103,127]),6,13)==1
assert pow(prod([43,67,73,103,151]),6,13)==12

def allowed_d(n):
 while n%2==0 or gcd(n,465)>1:n+=1
 return n

def lower_a2(U):
 n=104*465*U
 lo=1;hi=10**12
 while lo<hi:
  d=(lo+hi)//2
  if d*d-97*d+10816>=n:hi=d
  else:lo=d+1
 return lo,allowed_d(lo)
assert lower_a2(U0)==(141737674,141737677)
assert lower_a2(Ustar)==(591127529,591127529)
Amin=465*U0
# a≥3: p²+p+1≤(D+7)/2 and T≤(D+7)/(1+43+43²).
def cap(d):
 p=(isqrt(4*((d+7)//2)-3)-1)//2
 return d*p+(d+7)//1893
lo=1;hi=10**12
while lo<hi:
 d=(lo+hi)//2
 if cap(d)>=Amin:hi=d
 else:lo=d+1
assert lo==4210224079 and allowed_d(lo)==lo
print('a=2 D bounds basic, refined:',lower_a2(U0)[1],lower_a2(Ustar)[1])
print('a>=3 D bound:',lo)
