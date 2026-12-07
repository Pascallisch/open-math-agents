#!/usr/bin/env python3
"""Independent replay of the frozen one-and-two-block tree, using SymPy."""
import json
from fractions import Fraction
from pathlib import Path
from sympy import isprime

rows=json.loads(Path(__file__).with_name('three-crossings-residual-tree.json').read_text())
def sigma(s,a): return sum(s**j for j in range(a+1))
def f(pair): return Fraction(int(pair[0]),int(pair[1]))
for row in rows:
 p,q,A,h,s,L=(int(row[k]) for k in ('p','q','A','h','first_base','L'))
 assert q==3*p*p-4*p-8 and A==3*p-4 and 2*h==3*p-1
 assert all(isprime(x) for x in (p,q,s)) and h%s==0
 assert all(h%j for j in range(2,s))
 C=A*sigma(p,3)*sigma(q,2)-2*h*p**3*q**2
 assert C==int(row['C']) and C>0 and (L-1)*C<2*h*p**3*q**2<=L*C
 assert Fraction(A*sigma(p,2)*sigma(q,2),h*p**2*q**2)<2
 assert Fraction(A*sigma(p,3)*sigma(q,1),h*p**3*q)<2
 a=2
 for branch in row['branches']:
  assert branch['first_exponent']==a and sigma(s,a)<=L
  r=Fraction(A*s**a,h*sigma(s,a)); assert f(branch['residual'])==r and r>1
  product=1
  for t,e in branch['denominator_factors'].items():
   t=int(t); assert isprime(t) and e>0; product*=t**e
  assert product==r.denominator
  t=branch['forced_base']; assert t==max(map(int,branch['denominator_factors']))
  if branch['status'].startswith('CLOSED'):
   assert t in (p,q,s) or sigma(t,2)>L
  else:
   assert branch['status']=='EXPANDED' and t not in (p,q,s)
   b=2
   for child in branch['children']:
    assert child['exponent']==b and sigma(t,b)<=L
    rr=r*Fraction(t**b,sigma(t,b)); assert f(child['residual'])==rr
    expected='CLOSED: residual below 1' if rr<1 else ('CANDIDATE: residual equals 1' if rr==1 else 'OPEN')
    assert child['status']==expected; b+=2
   assert sigma(t,b)>L
  a+=2
 assert sigma(s,a)>L
print('PASS: physical arithmetic and complete specified two-block tree')
