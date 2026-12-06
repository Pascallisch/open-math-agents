from sympy import divisors,isprime,divisor_sigma
from math import isqrt,gcd
D=246;M=458;E=2;C=2*D+M;R=(M*M+D*M+D*D)**2+D*E*C*C
stats={};rows=[]
def add(k):stats[k]=stats.get(k,0)+1
for raw in divisors(R):
 L=int(raw);add('divisors')
 if (L-D+M)%C:continue
 s=(L-D+M)//C
 if s<8 or s%2:continue
 add('sieve_s')
 v=D*s-M;S,r=divmod(v*v+D*E,L)
 if r or S<=0 or S%4:continue
 A=(S+D)//2
 if (S+D)%2 or A%2==0:continue
 add('sieve_S')
 t,r=divmod(v+S*(s-1),D)
 if r or t<=0:continue
 h=s*s-4*t
 if h<=0:continue
 u=isqrt(h)
 if u*u!=h or (s-u)%2:continue
 p=(s-u)//2;q=(s+u)//2
 if p<3 or not isprime(p) or not isprime(q) or gcd(A,p*q)!=1:continue
 add('prime_fresh')
 actual=int(divisor_sigma(A));rows.append((L,s,t,p,q,A,S,actual));print('control',rows[-1], 'actual_difference',actual-S)
print('R',R,'counts',stats)
