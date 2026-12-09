import random, sys; sys.path.insert(0,'.')
from replay_b1 import *
random.seed(5); ok=mf=n=0
for es,eb in [(3,3),(4,2),(5,2),(6,2),(3,5)]:
    for K,lo,hi in boxes():
        if K>6: continue
        rg=ranges(es,eb,lo,hi)
        if not rg: continue
        for _ in range(400):
            q=random.randint(lo,hi); e=Ef(q,es); R=cd(s*sg(q,es),e); k=q*s-Lf(q)*(R-1)
            if not (0<k<D): continue
            u=q+R-1; U0=u-random.randint(0,1000); U1=u+random.randint(0,1000)
            n+=1; ok+= (u,k) in lat_enum(2*A%D,D,U0,U1,1,k)
            mf+= (u,k) not in lat_enum(2*A%D,D,U0,U1,1,k-1)
print('real-size planted (u,k): found',ok,'/',n,'; must-fail window k-1 misses',mf,'/',n)
