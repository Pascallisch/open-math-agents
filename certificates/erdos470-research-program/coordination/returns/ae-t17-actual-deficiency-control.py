#!/usr/bin/env python3
"""Thing 2: exact AE-T17 control, standard library only."""
from itertools import product
from math import gcd,isqrt,prod
D,n=819,11011
K=D*n
x,y,z=64591,67843,65839
f=[(3,2),(7,2),(11,2),(13,2),(x,1),(y,1),(z,1)]
def sigma(pairs):return prod(sum(p**j for j in range(a+1)) for p,a in pairs)
assert all(all(p%j for j in range(2,isqrt(p)+1)) for p,a in f)
N=K*x*y*z;E=sigma(f)-2*N
assert D==2*K-sigma(f[:4]) and K%D==0 and E==11424366954 and E%D==0
assert all(sigma([(p,a-(p==q)) for p,a in f])<2*(N//q) for q,_ in f)
coins=sorted(3**a*7**b*11**c*13**d for a,b,c,d in product(range(3),repeat=4))
steps=[1]
for v in coins:steps.append(steps[-1]|(steps[-1]<<v))
T=steps[-1].to_bytes((steps[-1].bit_length()+7)//8,'little')
def has(v):return 0<=v<=sum(coins) and ((T[v//8]>>(v%8))&1)
S=sum(coins);s=2*n-1
assert S==D*s and all(has(D*j) for j in range(s+1))
def forms(F,h):
 for k in range(1,(E-F)//h+1):
  if not has(k):continue
  low=max(1,-(-(E-h*k-D*s)//F))
  high=min(S,(E-h*k)//F)
  for B in range(low,high+1):
   rn=E-h*k-F*B
   if rn%D==0:yield B,k,rn//D
F=x+y
print('N,E,D,n,F',N,E,D,n,F)
print('complete unit row 0..',s)
for h in (x*y,x*z,y*z):
 assert F+h<E
 k=[i for i in range(1,(E-F)//h+1) if has(i)]
 assert k==[1]
 low=max(1,-(-(E-h-D*s)//F));high=min(S,(E-h)//F)
 m=D//gcd(F,D)
 residue=((-h//gcd(F,D))*pow(F//gcd(F,D),-1,m))%m
 assert (-h)%gcd(F,D)==0 and not list(forms(F,h))
 print('reserve',h,'B interval',low,high,'residue',residue,'mod',m)
def reconstruct(v):
 out=[]
 for d,S0 in zip(coins[::-1],steps[-2::-1]):
  if (S0>>v)&1:continue
  assert v>=d and (S0>>(v-d))&1
  out.append(d);v-=d
 assert v==0
 return out
for A in range(1,10000):
 if not has(A):continue
 R=E-x*A
 low=max(1,-(-(R-D*s)//y));high=min(S,R//y)
 for B in range(low,high+1):
  if not has(B) or (R-y*B)%D:continue
  j=(R-y*B)//D
  W=[x*v for v in reconstruct(A)]+[y*v for v in reconstruct(B)]+reconstruct(D*j)
  assert len(W)==len(set(W)) and sum(W)==E and all(0<v<N and N%v==0 for v in W)
  print('unmatched', A,B,j,'proper divisors',W)
  raise SystemExit
raise AssertionError('no control witness')
