"""Reconstruct the exponent screen by geometric sums and verify each positive control."""
from math import gcd,lcm,prod
from collections import Counter
from pathlib import Path
from sympy import divisors,divisor_sigma,factorint
import json
R=Path(__file__).resolve().parent
def val(n,p):
 v=0
 while n%p==0:v+=1;n//=p
 return v
def geometric_mod(x,m,L):
 # Geometric sum with m terms, from x^0 upwards, by concatenating blocks.
 acc=0;power=1;chunk=1;step=x%L
 while m:
  if m&1:acc=(acc+power*chunk)%L;power=power*step%L
  chunk=chunk*(1+step)%L;step=step*step%L;m//=2
 return acc
def main():
 Z=json.load(open(R/'direct-exponent-orders.json'));counts=Counter()
 for key,(b,O) in Z['plants'].items():
  l,q=map(int,key.split(','));assert q%l==1 and len(set(O))==len(O) and sum(O)==2*l**b and all(l**b*q**(b-1)%x==0 for x in O);counts['certificates']+=1
 for row in Z['rows']:
  n=row['n'];q=row['q'];P=n+q;P//=2**val(P,2);T=lcm(2,*[int(r-1) for r in factorint(P)])
  bounds={}
  for l in factorint(gcd(q-1,n+1)):
   if l==2:continue
   b,O=Z['plants'][f'{l},{q}'];bounds[l]=val(n+q,l)+b-1
   T=lcm(T,l**bounds[l])
  ok=[]
  for m in map(int,divisors(T)):
   if m<2:continue
   yes=True
   for l,k in factorint(m).items():
    if l in bounds and k>bounds[l]:yes=False;break
    for j in range(1,k+1):
     if l==2 and j==1 and q%4==3:continue
     W=geometric_mod(pow(q,l**(j-1),P),l,P)
     if gcd(W,P)==1:yes=False;break
    if not yes:break
   if yes:ok.append(m-1)
  assert ok==row['admissible_a'];counts['panels']+=1
 n=78975;h=13;assert n==13*25*3**5 and int(divisor_sigma(n))==2*n+26
 assert 13+9+3+1==2*h and all(n%d==0 for d in [13,9,3,1])
 e={(r['n'],r['q']):r['admissible_a'] for r in Z['rows']}
 assert e[23,3]==[1,2,5] and e[25,3]==[1] and 2 in e[243,5]
 assert e[5,7]==[1,2,5,8,17,26,53,80,161] and 242 not in e[5,7]
 assert val((7**243-1)//6,3)==5 and val(5*7**242+1,3)==1
 assert e[15,17]==[]
 print('PASS',dict(counts),'actual control',n,'q3',e[23,3],e[25,3],'ramified 3,7',e[5,7],'q17',e[15,17])
if __name__=='__main__':main()
