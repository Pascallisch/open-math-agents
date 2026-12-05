import ast, math
from itertools import product
from pathlib import Path
f=Path('/workspace/work/erdos470/reviews/full-20261203/research-race/hundredeighth/abundance-control.py')
t=ast.parse(f.read_text())
bases=next(ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign) and any(isinstance(z,ast.Name) and z.id=='bases' for z in n.targets))
assert len(bases)==61 and bases[0]==41 and max(bases)==2113
powers=[(3,1),(7,1),(11,1),(67,1),(41,2)]
seed=math.prod(p**e for p,e in powers)
coins=sorted(math.prod(p**k for (p,_),k in zip(powers,exp)) for exp in product(*(range(e+1) for _,e in powers)))[:-1]
s=sum(coins); bits=1
for d in coins: bits|=bits<<d
g=98
assert seed==26016837 and s==18974139
assert ((bits>>g)&((1<<(s-2*g+1))-1)).bit_count()==s-2*g+1
assert max(bases)*g<=s-2*g+1
assert 2*s>=seed+2*g-1
H=231*67*math.prod(p*p for p in bases)
S=384*68*math.prod(p*p+p+1 for p in bases)
E=S-2*H
assert 98<=E<=S-H-98
print('seed coins',len(coins),'interval size',s-2*g+1)
print('uniform inequalities slack',s-2*g+1-max(bases)*g,2*s-seed-2*g+1)
print('old divisor excess digits',len(str(E)),'positive',E>0,'upper slack positive',S-H-98-E>0)
X=40005;SX=79872;D=2*X-SX
assert D==138 and (2*X)%6==SX%6==0
print('prime count bound at q=79873: k >',79873*D,'/',2*X,'therefore k >=',79873*D//(2*X)+1)
