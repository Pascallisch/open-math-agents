from fractions import Fraction as Fr
from itertools import product
from sympy import nextprime
SUP=[]
for m in range(9,33,2):
 def walk(last,n,index,path):
  if n==0:
   if index>2: SUP.append((m,tuple(path)))
   return
  p=int(nextprime(last))
  while index*Fr(p,p-1)**n>2:
   if m%p:walk(p,n-1,index*Fr(p,p-1),path+[p])
   p=int(nextprime(p))
 walk(m-5,3,Fr(2*(m-3),m),[])

def factor(p,e):
 return Fr(p,p-1) if e is None else Fr(p**(e+1)-1,p**e*(p-1))
def idx(m,ps,es):
 z=Fr(2*(m-3),m)
 for p,e in zip(ps,es):z*=factor(p,e)
 return z

def target(m,ps,es):
 prodn=1;prods=1
 for p,e in zip(ps,es):
  prodn*=p**e;prods*=sum(p**j for j in range(e+1))
 return 2*(m-3)*prods-2*m*prodn

def covered(m,ps,es,E):
 B=m-6;w=[]
 for coords in product(*[range(a+1) for a in es]):
  z=1
  for p,i in zip(ps,coords):z*=p**i
  w.append((z,coords==es))
 mask=(1<<(E+1))-1;bits=1
 for v,top in w:
  if v>E:continue
  for _ in range(B):bits|=bits<<v;bits&=mask
  if not top and m*v<=E:bits|=bits<<(m*v);bits&=mask
 return bool((bits>>E)&1)
allcorners=[]
for m,ps in SUP:
 def ab(es):return idx(m,ps,es)>2
 corners=[]
 for es in product(range(1,9),repeat=3):
  if ab(es) and all(es[i]==1 or not ab(es[:i]+(es[i]-1,)+es[i+1:]) for i in range(3)):
   E=target(m,ps,es);assert E>0 and covered(m,ps,es,E);corners.append(es);allcorners.append((m,ps,es,E))
 # For all exponent boxes, None represents every exponent >=9. Saturated index is an upper bound.
 for es in product([*range(1,9),None],repeat=3):
  if idx(m,ps,es)<=2:continue
  mins=tuple(9 if e is None else e for e in es)
  assert any(all(a<=b for a,b in zip(c,mins)) for c in corners),(m,ps,es)
 print(m,*ps,'corners',len(corners),corners)
print('supports',len(SUP),'corners',len(allcorners),'all covered')
