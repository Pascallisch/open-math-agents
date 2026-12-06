from fractions import Fraction as F
from math import prod,isqrt
pr=lambda p: p>1 and all(p%d for d in range(2,isqrt(p)+1))
def sig(p,e):return (p**(e+1)-1)//(p-1)
def solve(q,r):
 ps=(3,5,q,r); steps=(2,2,2,4); seen=0; hits=[]
 def visit(H,S,ids,lo):
  nonlocal seen
  seen+=1
  if len(ids)==1:
   i=ids[0];p=ps[i]; den=p*S-2*H*(p-1); num=S-4*(p-1)
   if den and num%den==0:
    a=num//den
    if a>0:
     k=0
     while a%p==0:a//=p;k+=1
     if a==1 and k>=lo[i] and (k-lo[i])%steps[i]==0:hits.append((H,S,p,k))
   elif not den and num==0:raise Exception('nonisolated')
   return
  cap=F(S,H)*prod(F(ps[i],ps[i]-1) for i in ids)
  if cap==2:raise Exception('cap equal 2')
  cur=lo.copy()
  while True:
   n=H*prod(ps[i]**cur[i] for i in ids)
   if cap<2 and (2-cap)*n>4:break
   if cap>2 and F(S,H)*prod(F(sig(ps[i],cur[i]),ps[i]**cur[i]) for i in ids)>=2:break
   for i in ids:cur[i]+=steps[i]
  for pos,i in enumerate(ids):
   nxt=lo.copy()
   for j in ids[:pos]:nxt[j]=cur[j]
   for e in range(lo[i],cur[i],steps[i]):visit(H*ps[i]**e,S*sig(ps[i],e),tuple(j for j in ids if j!=i),nxt)
 visit(1,1,(0,1,2,3),[2,2,2,1])
 return seen,hits
supp=[(q,r) for q in (17,19,23) for r in range(37,16*(q-1)//(q-16)+1) if pr(r) and r%12==1 and r%5!=4 and r!=q]
print(supp)
for q,r in supp:
 n,h=solve(q,r);print(q,r,n,h)
