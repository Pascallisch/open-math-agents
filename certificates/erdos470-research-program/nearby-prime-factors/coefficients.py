"""Independent polynomial-ring check based on Team Nonexistence's coefficient replay."""
from itertools import product
from sympy import ZZ
from sympy.polys.rings import ring

R,i,j,l=ring('i,j,l',ZZ)
x=i+2
for pos,rev in product(range(3),(False,True)):
    a=j+2+(l if rev else 0)
    b=j+2+(0 if rev else l)
    w=a+b
    bases=[x,x+a,x+w]
    pi=bases[pos]
    u,v=[z for idx,z in enumerate(bases) if idx!=pos]
    k=pi*u**2*v**2
    sigma=(pi+1)*(u**2+u+1)*(v**2+v+1)
    s=sigma-k
    G=(sum(bases)+4)*s-9*sigma
    t=5*G+36
    polys=(2*w**2*s-3*x*G,2*(x+w)*G-(w-3)**2*s,
           10*w**2*s-3*x*t,2*(x+w)*t-5*(w-3)**2*s)
    for p in polys:
        assert min(p.values())>0 and p[(0,0,0)]>0
    print(pos,rev,[(len(p),min(p.values()),p[(0,0,0)]) for p in polys])
