from pathlib import Path
from math import prod
import runpy
here=Path(__file__).resolve().parent
run=runpy.run_path(str(here/'free-powers.py'))['solutions']
controls=[(219,1,((3,5),(5,2),(17,2),(73,1))),
          (119,1,((3,4),(7,3),(11,2),(17,1))),
          (35,5,((3,2),(5,3),(7,1)))]
for u,donor,factors in controls:
    n=prod(p**e for p,e in factors)
    e=prod((p**(v+1)-1)//(p-1) for p,v in factors)-2*n
    k=sum(v%2==0 for p,v in factors)
    assert e>0
    hits,stats=run(u,donor,k,e)
    assert tuple(sorted(factors)) in hits
    print(u,donor,k,n,e,'solutions',len(hits),stats['nodes'])
