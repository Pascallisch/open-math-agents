"""Exact uniform 32-even count for the coprime two-output lane, mixed allowed."""
from pathlib import Path
from fractions import Fraction as F
from math import prod
from contextlib import redirect_stdout
from io import StringIO
import runpy
with redirect_stdout(StringIO()):
 z=runpy.run_path(str(Path(__file__).with_name('coprime-two-even-check.py')))
B, C, M, tail, odd, rep, pr=z['B'],z['C'],z['M'],z['tail'],z['odd'],z['rep'],z['is_prime']
ratio=lambda L,R:odd(M)*tail(L,R)
r0=F(1,100002)
def U(L,h):
 return prod(1+max(r0,F(1,2*L*j)) for j in range(1,h+1))
def check(name,v):
 assert v<2,(name,v)
 print(name, 'exactly < 2; decimal display',float(v))
check('zero small pure',B*U(317,31))
check('one small pure, not 5',B*F(9,8)*U(317,30))
check('one small pure at 5, smaller output >=337',ratio(337,19531)*F(5,4)*U(337,30))
assert [q for q in range(314,337) if pr(q)]==[317,331]
for L in (317,331):
  ps=[p for p in range(2*L+1,100003,2*L) if pr(p)]
  f=sorted([F(1,p-1) for p in ps]+[r0]*30,reverse=True)
  check('one small pure at 5, exact smaller output '+str(L),ratio(L,19531)*F(5,4)*prod(1+v for v in f[:30]))
  print('  number of prime progression members below cutoff',len(ps))
check('two small pure, no 5',B*F(9,8)*F(11,10)*U(317,29))
check('pair 5,7 without anchor',B*F(5,4)*F(49,48)*F(31,32)*U(317,29))
rest=max(v for v,p,S in z['extra'] if (p,S)!=(61,(3,7,31)))
assert rest < F(1996425,10**6)
check('two small pure, 5 and p>=13, nonmax mask',rest*U(19531,29))
assert rep(61,5)==14076605 and rep(5,11)==12207031 and rep(5,7)==19531
m=[p for p in range(2*19531+1,100003,2*19531)]
assert m==[39063,78125] and not any(map(pr,m))
check('single maximal mask p61, no small mixed base',C*(1+r0)**29)
