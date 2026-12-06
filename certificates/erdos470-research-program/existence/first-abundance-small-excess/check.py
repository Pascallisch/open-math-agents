import sympy as s
from math import prod

def row(n,p,E,ds):
 m=n//p; h=n
 while h%p==0:h//=p
 tm=E//p; mask=(1<<(E+1))-1
 A=1
 for d in s.divisors(m)[:-1]:
  if d<=tm:A|=A<<int(d)
 A &= (1<<(tm+1))-1
 B=1
 for d in s.divisors(h):
  if d<=E:B=(B|(B<<int(d)))&mask
 b=hits=0
 for t in range(tm+1):
  if (B>>(E-p*t))&1:b+=1;hits+=(A>>t)&1
 return (A.bit_count()+b-(tm+1),hits)

allrows=[]
for line in open('scan.out'):
 n,E=map(int,line.split())
 if E>2000:continue
 factors=s.factorint(n);vals={p:row(n,p,E,None) for p in factors};allrows.append((n,E,vals))
print('count',len(allrows));print('nonpositive rows',sum(x[0]<=0 for _,_,v in allrows for x in v.values()));print('nonpositive examples',[(n,e,p,x) for n,e,v in allrows for p,x in v.items() if x[0]<=0][:10]);print('smallest excess controls',[(n,e,v) for n,e,v in allrows if e==6]);print('nonpositive rows with no intersection',sum(x[0]<=0 and x[1]==0 for _,_,v in allrows for x in v.values()));print('largest fails',sum(v[max(v)][0]<=0 for _,_,v in allrows));print('all fail',sum(all(x[0]<=0 for x in v.values()) for _,_,v in allrows))
for n,e,v in allrows:
 if all(x[0]<=0 for x in v.values()) or v[max(v)][0]<=0:print(n,e,v)
