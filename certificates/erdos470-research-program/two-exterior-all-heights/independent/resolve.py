from fractions import Fraction as F
from math import gcd
from collections import Counter
P=(3,11,13,23,29,31)
opts={p:{int(t[0]):int(t[1]) for t in (x.split() for x in open(f'{p}.txt'))} for p in P}
def prod(a):
 r=1
 for x in a:r*=x
 return r
def fi(p,e):return F(sum(p**i for i in range(e+1)),p**e)
C=Counter(); un=[]; witness=[];MAX=2000000

def walk(pr,ex,free,depth):
 C['nodes']+=1
 if C['nodes']>MAX:un.append((pr,ex,free,'node limit'));return
 if depth>160:un.append((pr,ex,free,'depth'));return
 low=prod(fi(p,e) for p,e in zip(pr,ex))
 high=prod(F(p,p-1) if f else fi(p,e) for p,e,f in zip(pr,ex,free))
 n=prod(p**e for p,e in zip(pr,ex))
 if high<=2:C['low']+=1;return
 if low>2+F(18,n):C['high']+=1;return
 fixedsig=prod(sum(p**i for i in range(e+1)) for p,e,f in zip(pr,ex,free) if not f)
 if 18%gcd(n,fixedsig):C['gcd']+=1;return
 idx=[i for i,f in enumerate(free) if f]
 if not idx:
  E=int((low-2)*n)
  if E in (6,18):witness.append((pr,ex,E))
  else:C['exact_other']+=1
  return
 i=min(idx,key=lambda j:pr[j]**(ex[j]+1))
 fixed=list(free);fixed[i]=False;walk(pr,ex,tuple(fixed),depth+1)
 nex=list(ex);nex[i]+=2 if i<6 else 1;walk(pr,tuple(nex),free,depth+1)
for line in open('survivors.txt'):
 p,q,pc,qc,*es=map(int,line.split())
 pr=P+(p,q); ex=tuple(es)+(pc,qc)
 free=tuple(bool(opts[r][e]) for r,e in zip(P,es))+(pc==2,qc==2)
 walk(pr,ex,free,0)
print(dict(C),'unresolved',len(un),'witnesses',len(witness))
open('unresolved.txt','w').write('\n'.join(map(str,un)))
open('witnesses.txt','w').write('\n'.join(map(str,witness)))
