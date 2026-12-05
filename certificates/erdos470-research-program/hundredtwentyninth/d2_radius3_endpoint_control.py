"""Actual endpoint controls and a separately labeled formal countercontrol."""
from sympy import divisor_sigma,divisors,isprime
M=315;S=int(divisor_sigma(M));s=S-M;m=M//3
assert S==2*M-6 and s==309
p=s-2
assert p==307 and isprime(p) and p>2*m and M%p
for a in (0,1,2):
 n=M*p**a;sn=int(divisor_sigma(n))-n;bits=1
 for d in divisors(n):
  if d<n:bits|=bits<<int(d)
 miss=((1<<(sn+1))-1)^bits
 assert miss==(1<<2)|(1<<(sn-2))
 print('actual M,p,a,proper sum,radius:',M,p,a,sn,3)
# Formal endpoint p=s−4 can lose radius 3, but no actual precursor can
# realize it: here the base subset-sum set is artificially stipulated.
M=33;s=M-6;p=s-4
A=sum(1<<n for n in range(s+1) if n not in (2,s-2))
Y=A|(A<<M);Z=0
for t in range(s+1):
 if (A>>t)&1:Z|=Y<<(p*t)
top=s*p+2*M-6
missing=[n for n in range(top+1) if not ((Z>>n)&1)]
assert missing==[2,25,58,94,587,623,656,679]
assert all(v%3 for v in missing) and int(divisor_sigma(M))!=2*M-6
print('formal-only M,p,holes:',M,p,missing,'actual deficiency',2*M-int(divisor_sigma(M)))
