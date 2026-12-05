from math import gcd,isqrt,prod

def smallprime(q): return q>=2 and all(q%d for d in range(2,isqrt(q)+1))
def certify(n,fac):
 assert prod(q**e for q,e in fac)==n-1
 assert all(smallprime(q) for q,e in fac)
 witnesses=[]
 for q,e in fac:
  a=next(a for a in range(2,1000) if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1)
  witnesses.append((q,a))
 return witnesses
r,s,L,M=1974361,1855171,1461606049,2369005216117379957623141
facts={r:[(2,3),(3,1),(5,1),(16453,1)],s:[(2,1),(3,3),(5,1),(6871,1)],L:[(2,5),(3,2),(7,1),(41,1),(17683,1)],M:[(2,2),(3,3),(5,1),(6871,1),(113489,1),(221747,1),(25371187,1)]}
for n,f in facts.items(): print('primality',n,'witnesses',certify(n,f))
t,Q=1847221,1137409090021
for n,f in [(t,[(2,2),(3,1),(5,1),(17,1),(1811,1)]),(Q,[(2,2),(3,2),(5,1),(7,1),(17,1),(109,1),(269,1),(1811,1)])]: print('primality',n,'witnesses',certify(n,f))
assert t*t+t+1==3*Q and t%23==22 and pow(Q%23,11,23)==1
assert r*r+r+1==3*7*127*L and sum(s**i for i in range(5))==5*M
U=r*r*s**4; S=(r*r+r+1)*sum(s**i for i in range(5))
A,B,X=13335,13312,40005
K,J=B*S,A*U
assert K<J and (K-J)%23==0 and J%23 and r%23 not in (0,1) and s%23 not in (0,1)
assert all(pow(a%23,11,23)==1 for a in (L,M))
print('deficient and modulo 23 control verified')
assert S%3==0 and S%9!=0
U2=U*t*t; S2=S*(t*t+t+1)
assert U2%9==1 and S2%9==0 and S2%27!=0
assert B*S2<A*U2 and (B*S2-A*U2)%23==0
print('extended control: deficient, 23-adically compatible, U=1 mod 9, v3(sigma U)=2')
# independently lift t=2 through 23^5; use modular Horner summation
F=lambda t:K*sum(pow(t,i) for i in range(23))-J*t**22-A*23
u=2
for k in range(1,5):
 mod=23**k
 assert F(u)%mod==0
 choices=[u+j*mod for j in range(23) if F(u+j*mod)%(23*mod)==0]
 assert len(choices)==1
 u=choices[0]
print('unique Hensel control t mod 23^5:',u,'verified:',F(u)%23**5==0)
