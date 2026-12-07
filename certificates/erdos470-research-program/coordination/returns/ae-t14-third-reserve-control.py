#!/usr/bin/env python3
"""Thing 2: third-reserve formal candidate at the same actual E, but no hit."""
from math import gcd,prod
from itertools import product
f=[(3,2),(5,1),(11,1),(19,1),(113,1)]
def sigma(f):return prod(sum(p**i for i in range(a+1)) for p,a in f)
def divs(F):
 D=[1]
 for p,a in F:D=[d*p**i for d in D for i in range(a+1)]
 return sorted(D)
def atoms(D):
 A={0}
 for d in D:A|={a+d for a in A}
 return A
N=prod(p**a for p,a in f)
E=sigma(f)-2*N
assert (N,E)==(1062765,8550)
assert all(sigma([(p,a-(p==r)) for p,a in f])<2*(N//r) for r,a in f)
K,S0,L,n,x,y,z=171,171,171,1,5,113,11
assert n*L==S0 and N==K*x*y*z and S0 and E%S0==0
F=x+y; g=gcd(F,L); e=E//S0
assert 2*e<F//g
D=divs([(3,2),(19,1)]); A=atoms(D)
J={a//S0 for a in A if a%S0==0}
assert J=={0,1}
expected={565:{15:[(12,0)]},55:{},1243:{}}
for h,yes in expected.items():
 assert F+h<E
 C={}
 for B,k,j in product(range(1,max(A)+1),sorted(A-{0}),sorted(J)):
  if F*B+h*k+L*j==E:C.setdefault(B,[]).append((k,j))
 assert C==yes and not C.keys()&A
 print('reserve',h,'formal candidates',C)
w=[5,9,11,15,19,45,55,95,99,113,165,171,209,285,339,495,565,855,1017,1045,1243,1695]
assert len(w)==len(set(w)) and sum(w)==E and all(d<N and N%d==0 for d in w)
print('N,E',N,E,'unit',sorted(J),'pair',x,y,'actual proper coins',w)
