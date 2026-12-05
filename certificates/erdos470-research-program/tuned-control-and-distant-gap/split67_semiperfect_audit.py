"""Independent interval-fold audit; integer arithmetic and Sympy divisors."""
import ast
from pathlib import Path
from sympy import divisors
P=ast.literal_eval(next(n.value for n in ast.parse(Path(__file__).with_name('split67_abundant_tuned.py').read_text()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='P'))[:61]
H=231*67*41**2
D=[int(d) for d in divisors(H) if d<H]
s=sum(D); assert (H,s)==(26016837,18974139)
bits=1
for d in D: bits |= bits<<d
assert ((bits>>98)&((1<<(s-195))-1))==(1<<(s-195))-1
for p in P[1:]:
 assert p*98<=s-195 and (p+1)*s>=H+195
 H,s=H*p*p, (H+s)*(p*p+p+1)-H*p*p
E=s-H
assert 98<=E<=s-98
print('Seed interval and all',len(P)-1,'folds verified; excess is inside final interval.')
print('Therefore the original 61-base divisor and its multiples are semiperfect.')
