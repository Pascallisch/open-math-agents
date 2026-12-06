"""Exact output-prime and square-root replay for E=6, squarefree kernel 3."""
from math import gcd,isqrt,prod
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def primes(n):
    ans=[]
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            ans.append(p);n//=p
    if n>1:ans.append(n)
    return ans
F={17:103,29:59,37:18427,41:83,53:107,61:367}
byclass=[m for m in range(1,73,2) if all(q%4==1 and q!=5 for q in primes(m))]
assert byclass==[1,13,17,29,37,41,53,61]
for m,q in F.items():
    assert prime(q) and q%4==3 and q!=3 and pow(3,2*m,q)==1
print('odd half-indices below 73:',byclass,'excluded by output witnesses',F)
Q=3**25;D=(3*Q-1)//8
R=[797161,398581]
assert prod(R)==D and all(prime(p) and p%4==1 for p in R)
M=[]
for p in R:
    roots=[x for x in range(p) if (x*x+9)%p==0]
    assert len(roots)==2
    M.append(roots)
a,b=R
C=sorted({(u*b*pow(b,-1,a)+v*a*pow(a,-1,b))%D for u in M[0] for v in M[1]})
assert len(C)==4 and gcd(D,30)==1
mins=[]
for u in C:
    y=next(u+k*D for k in range(30) if u+k*D>0 and gcd(u+k*D,30)==1)
    mins.append(y)
m=min(mins)
floor=Q*m*m
assert (m*m+9)%D==0
assert 3**145*(15*3**145-41)//4>floor
print('e=25 exact odd output D',D,'prime factors',R)
print('root classes of h^2=-9',C,'least odd 3,5-free h',m)
print('analytic lower bound for E6, kernel3, 9|N and 5 free:',floor)
print('branch a>=145 already exceeds bound by h^2+9>=10D')
