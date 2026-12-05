from fractions import Fraction as F
from math import gcd
P=(3,11,13,23,29,31)
opts={p:{int(t[0]):int(t[1]) for t in (x.split() for x in open(f'{p}.txt'))} for p in P}
def prod(a):
 r=1
 for x in a:r*=x
 return r
def fi(p,e):return F(sum(p**i for i in range(e+1)),p**e)
counts={'raw':0,'index':0,'fixed_gcd':0,'survive':0}
surv=[]
for line in open('hits.txt'):
 p,q,pc,qc,*ex=map(int,line.split());counts['raw']+=1
 n=prod(r**e for r,e in zip(P,ex))*p**(1 if pc==1 else 2)*q**(1 if qc==1 else 2)
 L=prod(fi(r,e) for r,e in zip(P,ex))*fi(p,1 if pc==1 else 2)*fi(q,1 if qc==1 else 2)
 H=prod(F(r,r-1) if opts[r][e] else fi(r,e) for r,e in zip(P,ex))*(fi(p,1) if pc==1 else F(p,p-1))*(fi(q,1) if qc==1 else F(q,q-1))
 if L>2+F(18,n) or H<=2: counts['index']+=1;continue
 sig=prod(sum(r**i for i in range(e+1)) for r,e in zip(P,ex) if not opts[r][e])
 if 18%gcd(sig,prod(P)*p*q):counts['fixed_gcd']+=1;continue
 counts['survive']+=1;surv.append(line.strip())
print(counts)
open('survivors.txt','w').write('\n'.join(surv)+ ('\n' if surv else ''))
