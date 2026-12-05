#!/usr/bin/env python3
"""All k>=1 in N=3²*5^k*11*r; finite carry-state proof, stdlib only."""
from math import isqrt

def prime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def subsets(items):
 S={0}
 for a in items: S|={a+x for x in S}
 return S

def step(S,T,digit):
 Tmod=[[] for _ in range(5)]
 for t in T:Tmod[t%5].append(t)
 return {(s+t-digit)//5 for s in S for t in Tmod[(digit-s)%5]}

def check_small(r,k,T):
 high=(195-3*r)*5**k-39*(r+1)
 if high<=0:return True
 states={0}
 for _ in range(k):
  digit=high%5;high//=5;states=step(states,T,digit)
 return any(high-s in T for s in states)

rs=[r for r in range(7,65) if r!=11 and prime(r)]
assert rs==[7,13,17,19,23,29,31,37,41,43,47,53,59,61]
for r in rs:
 T=subsets([1,11,r,11*r,3,33,3*r,33*r])
 C=195-3*r;K=39*(r+1);n=-K;states={0};L=0
 # Digits of -K are eventually all 4, with remaining quotient -1.
 while n!=-1:
  digit=n%5;n=(n-digit)//5;states=step(states,T,digit);L+=1
 assert C>0 and C*5**L>K
 for k in range(1,L): assert check_small(r,k,T), (r,k)
 seen={};count=0
 while frozenset(states) not in seen:
  seen[frozenset(states)]=count
  # For every k>=L, after k low digits the remaining target is C-1.
  assert any(C-1-s in T for s in states), (r,L+count)
  states=step(states,T,4);count+=1
  assert count<=100
 period=count-seen[frozenset(states)]
 assert period==1
 print('r',r,'initial digits',L,'states',len(seen),'cycle',period)
# Genuine strictly primitive abundant control with an explicit two-row certificate.
N=3**2*5*11*7;H=5*11*7
sig=lambda n: sum(d for d in range(1,n+1) if n%d==0)
assert N==3465 and sig(N)-2*N==558
assert len({35,385,33,105})==4
assert sum((35,385,33,105))==558 and all(N%d==0 and d<N for d in (35,385,33,105))
assert all(sig(N//p)<2*(N//p) for p in (3,5,7,11))
assert all(H%d==0 for d in (35,385,11)) and 33==3*11 and 105==3*35
print('control N=3465 E=558; 558=35+385+33+105; all four prime deletions deficient')
