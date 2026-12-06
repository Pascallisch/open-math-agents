"""Independent small residue checks, not a substitute for the original group theorem."""
from math import gcd,isqrt
B=9*313*17047**4*2159636974787**2
def blk(p,e,m):
 # evaluate the geometric sum by halving the number of terms
 def inner(k):
  if k==0:return (1,0)
  u,v=inner(k//2)
  a,b=u*u%m,v*(1+u)%m
  return (a*p%m,(b+a)%m) if k%2 else (a,b)
 return inner(e+1)[1]
S=2*13*157*95467*84453435623223761*48854911779665276071
assert S==13*314*((17047**5-1)//17046)*(1+2159636974787+2159636974787**2)
assert gcd(B,S)==1
ss=[(l,B%l,S%l,(2*B-8)%l) for l in (2,3,5,13,79,157,313)]
for row in ss: print(*row)
unitset={pow(313,j,79) for j in range(78)}
assert unitset=={p*p%79 for p in range(1,79)}
assert B%157==4 and B%79!=4 and (-8*pow(S,-1,79))%79 not in unitset
assert (2*B-8)*pow(S,-1,79)%79 in unitset
assert S%313==(-8)%313
for p in [i for i in range(69,2000,2) if all(i%d for d in range(3,isqrt(i)+1,2))]:
 for k in range(1,8):
  e=312*k
  assert [pow(p,e,m) for m in (16,9,169)]==[1]*3
  assert [blk(p,e,m) for m in (8,3,13)]==[1]*3
  for ell in (79,313):
   assert blk(p,e,ell)==((e+1)%ell if p%ell==1 else 1)
print("singular and exceptional checks passed on fresh prime controls")
p=1879
assert all(p%d for d in range(2,isqrt(p)+1)) and p%313==1
print("fresh p=1879 at exponent 624 changes sigma mod313 to",S*blk(p,624,313)%313)
for k in range(2,30):
 t=blk(317,312*k,79)
 if t and t not in unitset:
  H=B*pow(79,312,79)*pow(317,312*k,79)%79
  SH=S*blk(79,312,79)*t%79
  assert (2*H-8)*pow(SH,-1,79)%79 in unitset
  print("pure 79 obstruction repaired at modulus 79 alone by p=317 with exponent",312*k)
  break
else: raise RuntimeError("no conditional 79 control")
