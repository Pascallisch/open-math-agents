"""Exact all-height support/valuation screens and a local non-solution control."""
from fractions import Fraction
from math import prod,gcd
from sympy import primerange
pr=[int(p) for p in primerange(43,1000)]
odd=[p for p in pr if gcd(p+1,105)==1]
assert odd[:8]==[43,61,67,73,103,127,151,157]
rank10=sorted(odd[:8]+[p for p in pr if p not in odd[:8]][:2])
assert rank10==[43,47,53,61,67,73,103,127,151,157]
I=prod((Fraction(p,p-1) for p in rank10),start=Fraction(1))
assert I<Fraction(15,13)
print('10-base upper index for >=8 odd blocks:',I)
# Direct prime-output conflict excludes the minimal squarefree 20-base support.
assert odd[:20]==[43,61,67,73,103,127,151,157,163,193,211,241,271,277,283,313,331,337,367,373]
assert 314==2*157
for z in (157,313):
 q=[p for p in odd if p!=z][:20]
 assert q[-1]==397
 J=prod((Fraction(p+1,p) for p in q),start=Fraction(1))
 assert J<Fraction(15,13)
 print('20-singleton optimistic index omitting',z,':',J)
assert prod((Fraction(p+1,p) for p in odd[:18]),start=Fraction(1))<Fraction(15,13)
# Last-square mod-7 table; r=U/sigma(U) mod 7.
table={r:[q for q in range(1,7) if ((1+r)*q*q+q+1)%7==0] for r in range(1,7)}
assert table=={1:[5],2:[],3:[],4:[1,3],5:[],6:[6]}
print('terminal square mod7 table:',table)
# Actual 9-block prefix, no formal sigma inputs.
P=[59,71,83,89,101,113,131]
V=43*61*prod(p*p for p in P)
SV=44*62*prod(p*p+p+1 for p in P)
assert gcd(V,SV)==gcd(SV,105)==1 and SV%3==1
assert (V%7,SV%7)==(5,6) and (V*pow(SV,-1,7))%7==2
D=15*V-13*SV
assert D==1886982229943760239777622868793 and D>0
print('real 9-block prefix has mod7 ratio 2 and no possible terminal square; 45V deficiency:',6*D)
# 2-adic target value example.
assert (-7*pow(15,-1,8))%8==7
print('k>=2 odd-exponent blocks imply V=7 mod8; squarefree rank is at least 22.')
