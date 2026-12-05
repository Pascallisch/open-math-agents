from math import gcd,lcm
from pathlib import Path
from runpy import run_path
root=Path(__file__).resolve().parents[1]
allowed=run_path(str(root/'hundredfiftysecond'/'odd-cyclotomic-screen.py'))['allowed']
A=8633; B=8064; M=2*B
T=lcm(256,9*2,7*6,5*4,89*88,97*96)
assert T==7657816320
sq={z*z%M for z in range(M) if gcd(z,M)==1}
rM=[r for r in range(17,M,24) if gcd(r,M)==1]
def geom(r,n,mod):
 t=1;s=0
 for _ in range(n):s=(s+t)%mod;t=t*r%mod
 return s
classes=[]
for a in range(3,100,2):
 m=a+1
 if T%m:continue
 mask=allowed(m)
 if not mask:continue
 nums=set()
 while mask:
  bit=mask&-mask;i=bit.bit_length()-1;mask-=bit
  x=i//96+1;y=i%96+1
  r=(x+89*((y-x)*pow(89,-1,97)%97))%A
  v=geom(r,m,A)
  assert gcd(v,A)==1
  k=(-r*pow(v,-1,A))%A
  if k%24==16:nums.add(k)
 lows=set()
 for r in rM:
  k=(B+1-r)*pow(pow(r,a,M),-1,M)%M
  if k>=A or k%24!=16:continue
  U=(r+k*geom(r,m,M))*pow(A,-1,M)%M
  if U in sq:lows.add(k)
 pre=sorted(nums&lows)
 post=[k for k in pre if any((r+k*geom(r,m,5))%5 in (2,3) for r in range(1,5))]
 if not post:classes.append((a,pre))
print('exact local dominance classes:',classes)
assert [a for a,_ in classes]==[5,11,23,29,35,55,65,69,71,79,87,89]
