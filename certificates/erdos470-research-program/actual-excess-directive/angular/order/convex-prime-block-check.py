"""Small exact regressions for the mixed-block comparison and physical consequences."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path
import contextlib
import io
from runpy import run_path

@lru_cache(None)
def block(r,b):
    S=sum(r**j for j in range(b+1))
    moment=sum(j*r**j for j in range(1,b+1))
    return Fraction(moment-b*S,moment),S,r**b,b+1

blocks=[(r,b) for r in (2,3,5,7) for b in (1,2,3,4)]
crossings=0
for row in combinations_with_replacement(blocks,4):
    prefix_sigma=prefix_base=D=1
    for _,S,power,count in sorted(block(*pair) for pair in row):
        for alpha in (1,2,3,4,5,9,17,32):
            beta=alpha*prefix_sigma//prefix_base+1
            if alpha*prefix_sigma*S>=beta*prefix_base*power:
                assert alpha*prefix_sigma*S < (alpha+1)**(D*count)
                crossings+=1
        prefix_sigma*=S
        prefix_base*=power
        D*=count
print('exact mixed-block threshold crossings checked:',crossings)
with contextlib.redirect_stdout(io.StringIO()):
    old=run_path(str(Path(__file__).with_name('primitive-height-divisor-count.py')))
sigma,spf,limit=old['sigma'],old['small'],old['limit']
tests={3:0,5:0}
for N in range(3,limit+1,2):
    if sigma[N]<=2*N:continue
    n=N
    parts=[]
    while n>1:
        p=spf[n]
        a=0
        while n%p==0:
            n//=p
            a+=1
        parts.append((p,a))
    if any(sigma[N//q]>=2*(N//q) for q,b in parts):continue
    for p,a in parts:
        M=N//p**a
        assert p**a*(p*sigma[M]-2*(p-1)*M)==sigma[M]+(p-1)*(sigma[N]-2*N)
        R=D=1
        for _,q,b in sorted((block(q,b)[0],q,b) for q,b in parts if q!=p):
            R*=q**b
            D*=b+1
            if p*sigma[R]>2*(p-1)*R:break
        assert p**a < p*sigma[R] < (p+1)**D
        if p>=5:
            assert p*sigma[R]<p**D and a+1<=D
        else:
            assert (3*sigma[R]-4*R)>=2 and 2*3**a<4**D
        tests[min(5,p)]+=1
print('strictly primitive odd controls, distinguished p=3:',tests[3], 'p>=5:',tests[5])
assert sigma[945]==1920 and 945==3**3*35 and 3*sigma[35]-4*35==4
print('sharp a=tau(M)-1 control:',945)
