"""Exact algebraic controls of the near-triple block descent and local filters."""
from math import gcd, isqrt
from itertools import product

def sigma(n):
    return sum({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)})

def rep(p,a):
    return (p**(a+1)-1)//(p-1)

def block(p,a,j):
    Q=rep(p,a)
    if (2*j*Q)%3:
        return None
    return p+2*j*Q//3, j*p**a+3*(p-1)//2

for p,a,j in ((11,1,-1),(29,1,-1),(3,2,3)):
    ans=block(p,a,j)
    if ans and ans[0]>0 and ans[1]>0 and sigma(ans[0])==ans[1]:
        assert 2*sigma(ans[0]*p**a)==3*(ans[0]*p**a-1)
        print('actual shift control',ans[0],p,a,j,'M',ans[0]*p**a)

count=0
for p,a,j in product((23,29,31,37,41,43,47,53,59,61),range(1,21),range(1,20)):
    ans=block(p,a,j)
    if not ans:
        continue
    T,S=ans
    assert (p**a>T)==(a>=2 and j==1)
    for b in range(a):
        assert 3*T*p**b-2*S*rep(p,b)==3+2*j*p**b*rep(p,a-b-1)
        count+=1
print('all partial deletion positions checked in',count,'formal arithmetic controls')

for p,a in product(range(1,5),range(20)):
    Q=sum(pow(p,b,5) for b in range(a+1))%5
    claim=pow(p,a,5)*(p- Q)%5==2
    assert claim==(p==1 and a%5==3 or p==3 and a%4 in (0,1))
for p,a in product((1,4,7),range(0,18,2)):
    Q=sum(pow(p,b,9) for b in range(a+1))%9
    if Q%3==0:
        assert Q//3==(a+1)//3%3
        assert (p+2*(Q//3))%3 != 0 if a in (8,14) else (p+2*(Q//3))%3==0
print('dominant residues verified modulo 5 and 9, including the height-two obstruction')

allow=[]
for v in range(140):
    if v%20==17 and v%7 and all((3*v+s)%7 for s in (-4,-2,2)):
        allow.append(v)
assert allow==[37,57,117]
print('complete team wheel modulo 140:',allow)
