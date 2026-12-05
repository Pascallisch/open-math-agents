from math import gcd
A=8633; B=8064; M=2*B

def chi(x,p):
 x%=p
 return 0 if x==0 else (1 if pow(x,(p-1)//2,p)==1 else -1)
def psig(x,p):return tuple(chi(z,p) for z in ((x+1)%p,(x*x+x+1)%p,(x*x-x+1)%p))
allowed=[]
for x in range(1,89):
 sx=psig(x,89)
 if not all(sx):continue
 for y in range(1,97):
  if psig(y,97)==sx:allowed.append((x,y))
print('pairs',len(allowed))
R=lambda r:sum(pow(r,i,A) for i in range(6))%A
kmap={}
for x,y in allowed:
 r=(x+89*((y-x)*pow(89,-1,97)%97))%A
 ra=R(r)
 assert gcd(ra,A)==1
 k=(-r*pow(ra,-1,A))%A
 kmap.setdefault(k,[]).append((x,y))
print('distinct k mod A',len(kmap))
squares={(z*z)%M for z in range(M) if gcd(z,M)==1}
invA=pow(A,-1,M)
valid=[]
for r in range(17,M,24):
 if gcd(r,M)>1:continue
 rp=pow(r,5,M);k=(B+1-r)*pow(rp,-1,M)%M
 if k%24!=16:continue
 ra=sum(pow(r,j,M) for j in range(6))%M
 U=(r+k*ra)*invA%M
 if U not in squares:continue
 valid.append((k,r,U))
print('valid modM rows',len(valid),'k residues',len(set(k for k,r,U in valid)))
ks=[]
for k in range(16,A,24):
 if k in kmap:
  rows=[(r,U) for km,r,U in valid if km==k]
  if rows:ks.append((k,len(rows),kmap[k][0],rows[0]))
print('k<A',len(ks),ks)
assert len(allowed)==990
assert [z[0] for z in ks]==[2464,6064,8584]
assert all(gcd(k,A)==1 for k,_,_,_ in ks)
