from math import gcd,isqrt
A=8633;B=8064
res={A*z*z%B for z in range(B) if gcd(z,B)==1}
def factors(n):
 out=[]
 for p in range(2,isqrt(n)+1):
  if n%p==0:
   out.append(p)
   while n%p==0:n//=p
 if n>1:out.append(n)
 return out
assert [d for d in range(1,137) if d in res]==[65,113]
assert pow((-A)%5,2,5)==4 and pow((-A)%113,56,113)==112
allowed=[d for d in range(1,A) if d in res and gcd(d*(d-1),A)==1 and all(pow((-A)%p,(p-1)//2,p)==1 for p in factors(d))]
assert len(allowed)==46 and allowed[0]==137
assert (A*73*73-137)%B==0 and (A*43*43+1)%137==0
print('below 137 residues: 65,113; both inert')
print('46 necessary D<A values:',allowed)
print('137 local roots Z=73 mod8064, Z=43 mod137')
