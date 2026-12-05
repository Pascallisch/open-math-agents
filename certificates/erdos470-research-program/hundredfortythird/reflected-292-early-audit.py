#!/usr/bin/env python3
from sympy import primerange,legendre_symbol,isprime,factorint
M=225;E=292; P=(101,103,107,109,113)
assert M==3**2*5**2
D=[d for d in range(1,M+1) if M%d==0]
assert sum(D)==403==13*31
Y=1
for d in D:Y|=Y<<d
late=list(primerange(293,1000))
expected={101:[281],103:[281],107:[281],109:[181,281],113:[181,281]}
expected_late={101:39,103:39,107:40,109:37,113:37}
for p in P:
 assert isprime(p) and 3*p>E and p*p>E
 R=Y|(Y<<p)
 assert not (R>>E)&1
 allowed=[]
 for q in primerange(p+1,E+1):
  assert 3*q>E and q*q>E
  if not ((R|(R<<q))>>E)&1:allowed.append(q)
 assert allowed==expected[p]
 Rall=R
 for q in allowed:Rall|=Rall<<q
 assert not (Rall>>E)&1
 x=403*p;y=450*(p-1)
 for q in allowed:x*=q;y*=q-1
 for k,q in enumerate(late,1):
  x*=q;y*=q-1
  if x>y:break
 assert k==expected_late[p]
 print('p',p,'early',allowed,'first saturated crossing late',k,'total further',k+len(allowed),'last late',q)
def eligible(r):
 return r%4==1 and all(legendre_symbol((-584*r)%l,l)==1 for l in (13,31))
assert [r for r in (101,103,107,109,113,181,281) if eligible(r)]==[101,113]
last=[r for r in primerange(293,374) if eligible(r)]
assert last==[373]
print('eligible early/pivot bases:',[101,113],'first eligible late prime:',last[0])

# E=292, 3|N forces 3∤sigma(N); an odd-exponent r therefore obeys r=1 mod 3.
assert all(r%3==2 for r in (101,113))
assert legendre_symbol(146%11,11)==1 and legendre_symbol(146%17,17)==-1
def self_output_ok(r):
 factors=factorint(r+1)
 if 73 in factors:return False
 return all(l==2 or legendre_symbol(146%l,l)==1 for l in factors)
pre=[r for r in primerange(293,1118) if r%3==1 and eligible(r)]
post=[r for r in pre if self_output_ok(r)]
assert pre[0]==373 and not self_output_ok(373)
assert post==[1117] and factorint(1118)=={2:1,13:1,43:1}
print('first odd base after self-output screen:',post[0], 'r+1 factors:',factorint(post[0]+1))
# Relaxed saturation with a distinct mandatory odd-exponent late base >=1117.
required={101:40,103:40,107:40,109:37,113:38}
for p in P:
 x=403*p*1117;y=450*(p-1)*(1117-1)
 for q in expected[p]:x*=q;y*=q-1
 k=1
 for q in late:
  if q==1117:continue
  if x>y:break
  x*=q;y*=q-1;k+=1
 assert k==required[p]
 print('p',p,'mandatory-odd relaxed crossing late',k,'total further',k+len(expected[p]))
