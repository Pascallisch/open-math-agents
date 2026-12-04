"""Check both unrestricted exterior primes over each of the 28 small-deficiency core exceptions."""
import importlib.util as util
from pathlib import Path
from fractions import Fraction as F
from math import prod
from itertools import count
from collections import Counter
l=Path(__file__).resolve().parent
def load(name,file):
 s=util.spec_from_file_location(name,l/file);m=util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('one','smooth-one-exterior.py');sf=load('sf','smooth-input-fast.py')
def initial():
 u=m.deficient_boxes()[0][0];cap=int(37/(2-u));out=[]
 def rec(i,h,sg,fs):
  if i==len(m.PRIMES):
   if 1<=2*h-sg<=37:out.append((h,sg,fs))
   return
  p=m.PRIMES[i];P=1
  while h*P<=cap:
   rec(i+1,h*P,sg*((p*P-1)//(p-1)),fs+(P,));P*=p
 rec(0,1,1,());return out
import sys
stats=Counter()
table=m.Certificates(sys.argv[sys.argv.index('--table')+1] if '--table' in sys.argv else None)
def axis(n,sg,powers,primes,free,U):
 stats['nodes']+=1
 if U<=2:return
 if sg>=2*n:
  for i in reversed(range(len(primes))):
   p=primes[i]
   while powers[i]>1:
    si=(p*powers[i]-1)//(p-1)
    if sg*(si-1)<2*n*si:break
    sg=sg//si*((si-1)//p);n//=p;powers=list(powers);powers[i]//=p
  if sg==2*n:return
  table.omission(n,sg,primes,powers)
  return
 pp,j=min((primes[i]*powers[i],i) for i in free);p=primes[j]
 axis(n,sg,powers,primes,tuple(x for x in free if x!=j),U*F(pp-1,pp))
 raised=list(powers);raised[j]*=p
 axis(n*p,sg//((pp-1)//(p-1))*((pp*p-1)//(p-1)),raised,primes,free,U)
def last(h,sg,fs,ps,lastp,free,U):
 cap=2/(2-U)
 for r in range(lastp+2,(cap.numerator-1)//cap.denominator+1,2):
  if m.prime(r):
   stats['prime pairs or successors']+=1
   axis(h*r,sg*(r+1),fs+(r,),ps+(r,),free+(len(ps),),U*F(r,r-1))
for h,sg,fs in initial():
 d=2*h-sg
 for q in range(37,4*h//d+1,2):
  if not m.prime(q):continue
  U=F(sg*q,h*(q-1)); ps=m.PRIMES+(q,)
  if U<2:last(h*q,sg*(q+1),fs+(q,),ps,q,(len(ps)-1,),U)
  else:
   assert U>2
   Q=q
   while True:
    s=sg*((q*Q-1)//(q-1))
    if s>=2*h*Q:break
    last(h*Q,s,fs+(Q,),ps,q,(),F(s,h*Q))
    Q*=q

assert table.used==set(table.rows)
if '--write' in sys.argv:table.save(sys.argv[sys.argv.index('--write')+1])
print('small-deficiency smooth cores',len(initial()))
print('ordered prime pair and exponent-tree counts',dict(stats))
print('distinct explicit omitted-sum witnesses',len(table.rows))
