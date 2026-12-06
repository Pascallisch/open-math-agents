import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import json
from pathlib import Path
from math import prod
from itertools import product
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import sympy as s
x=s.symbols('x');ps=[x-4,x-2,x+2]
out=[]
for k in (69,87,93,111,123,129,141,159,177,183,2001,2139,2697):
    dd=s.divisors(k);atoms=list(map(s.S,dd))+[x/d for d in dd]
    atoms += [2*x-6-sum(atoms)]
    for ex in [(1,2,2),(2,1,2),(2,2,1)]:
        E=2*s.expand((x-3)*prod(sum(p**i for i in range(e+1)) for p,e in zip(ps,ex))-x*prod(p**e for p,e in zip(ps,ex)))
        opts=[]
        for a in product(*(range(e+1) for e in ex)):
            for i,coef in enumerate(atoms):
                f=s.Poly(k*coef*prod(p**j for p,j in zip(ps,a)),x)
                if f.degree()<=3:opts.append((a,i,f))
        V=np.array([[int(f.nth(j)) for a,i,f in opts] for j in range(4)],dtype=float)
        target=s.Poly(k*E,x);b=np.array([int(target.nth(j)) for j in range(4)])
        r=milp(np.ones(len(opts)),integrality=np.ones(len(opts)),bounds=Bounds(np.zeros(len(opts)),np.ones(len(opts))),constraints=LinearConstraint(V,b,b),options={'time_limit':8})
        if r.x is None:
            print(k,ex,r.message,flush=True);continue
        take=[o for v,o in zip(r.x,opts) if v>.5]
        assert sum((f for a,i,f in take),s.Poly(0,x))==target
        out.append({'divides_C':k,'tail_exponents':ex,'rows':[(a,i) for a,i,f in take]})
        print(k,ex,len(take),flush=True)
p=Path('research-race/hundredseventyninth/exterior-divisor-experiment.json')
p.write_text(json.dumps(out,separators=(',',':'))+'\n')
