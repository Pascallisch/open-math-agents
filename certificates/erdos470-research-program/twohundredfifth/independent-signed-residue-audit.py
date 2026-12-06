"""Direct per-cell independent audit; no author code imported."""
from pathlib import Path
from math import gcd,isqrt
import json
R=Path(__file__).resolve().parents[1]
x=json.loads((R/'hundredninetyninth/sole3-small-support-masks.json').read_text())
P=x['palette']; masks=list(map(int,x['remaining_deficient_masks'])); L=720
prime=lambda n:n>1 and all(n%d for d in range(2,isqrt(n)+1))
def smooth(x):
 for p in (2,3):
  while x%p==0:x//=p
 return x==1
bad=[p for p in range(5,722) if prime(p) and 720%(p-1)==0 and not smooth(p+1)]
FULL=(1<<len(masks))-1
contains={p:sum(1<<j for j,m in enumerate(masks) if m>>i&1) for i,p in enumerate(P) if p!=3}
tab={}
for p in set(bad)|set(contains):
 h=(p-1)//gcd(p-1,L)
 tab[p]=([pow(2,h*i,p) for i in range(L)],[pow(3,h*j,p) for j in range(L)],h)
five=contains[5]
print('bad',bad,flush=True)
for d in (-1,-5,-7,-11,-13,-17,-19):
 targets={p:pow(d%p,t[2],p) for p,t in tab.items()}
 results=0;cells=0
 # only cells whose bad-prime exact conditions all fail survive
 for i in range(L):
  for j in range(L):
   if any(tab[p][0][i]*tab[p][1][j]%p==targets[p] for p in bad):continue
   poss=FULL
   for p,inc in contains.items():
    yes=tab[p][0][i]*tab[p][1][j]%p==targets[p]
    if not yes:poss&=~inc
    elif L%(p-1)==0:poss&=inc
    if not poss:break
   if poss:cells+=1;results|=poss
 print(d, 'all',results.bit_count(),'with5',(results&five).bit_count(),'without5',(results&~five).bit_count(),'cells',cells,flush=True)
