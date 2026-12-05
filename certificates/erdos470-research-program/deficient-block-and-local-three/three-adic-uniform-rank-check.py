from math import prod

def test(s,a,extra):
 k=2+2*3**(2*s-1);prec=2*s+7;M=3**prec;wide=3**(prec+s)
 for tweak in range(10):
  ps=[1+3**s*a+3**(s+1)*(j+(extra if j==k-2 else 0)) for j in range(k-1)]
  ps[-1]+=3**(s+1)*k*tweak
  A=prod((p+1) for p in ps)%wide; B=prod(ps)%wide
  D=(A-2*B)%wide;T=(2-A)%wide;g=3**s
  assert D%g==T%g==0 and D%(3*g)!=0
  x=(T//g)*pow(D//g,-1,M)%M
  if x in ps:continue
  ps.append(x)
  assert len(set(p%M for p in ps))==k
  assert all((p-1)%(3**(s+1))==3**s*a for p in ps)
  assert (prod(p+1 for p in ps)-2*(prod(ps)+1))%M==0
  return k,prec,x
 raise AssertionError('no distinct control')
for s in (1,2,3):
 for a in (1,2):print('s digit k precision p1',s,a,*test(s,a,0))
for s in (1,2,3):
 for t in (0,1,2):
  k=2+2*3**(2*s-1)*t
  for a in (1,2):
   M=3**(2*s+1);p=1+3**s*a
   v=(pow(p+1,k,M)-2*pow(p,k,M)-2)%M
   assert v//(3**(2*s))==(t-1)%3
print('uniform-rank obstruction and first lift confirmed')
