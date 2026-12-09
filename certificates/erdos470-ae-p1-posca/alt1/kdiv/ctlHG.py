import sys, json, random; sys.path.insert(0,'.')
from hgcert import cover_cert; from check_hg import check; from kdiv import setup
random.seed(7); A,s,D,p1,qmax,L=map(lambda v: v, setup(1)); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax))
res=[]
for off in [5, 10**6+17, 3*10**12+1, 4*10**16]:      # in window, early, middle, late intervals
    qs=p1+off; Ls=D*qs-2*A; M=random.randrange(2*A*s//Ls//2, 2*A*s//Ls)
    c=cover_cert(Ls*M,D,A,p1,qmax); v=check(c); res.append(('planted off=%d'%off, qs in c['found'], v, 'q*' if str(qs) in v else 'MISSING'))
c=cover_cert(2*A*s-D*7,D,A,p1,qmax)
import copy
t=copy.deepcopy(c); t['intervals'][3]['combo'][0]+=1; res.append(('tamper combo',check(t)))
t=copy.deepcopy(c); del t['intervals'][5]; res.append(('drop interval',check(t)))
t=copy.deepcopy(c); t['tail_lo']=c['tail_lo']-10**9; t['intervals'][-1]['r_hi']-=10**9; res.append(('shrink last interval',check(t)))
t=copy.deepcopy(c); t['found']=[p1+3]; res.append(('false found',check(t)))
c2=cover_cert(Ls*M,D,A,p1,qmax); t=copy.deepcopy(c2); t['found']=[]; res.append(('hide planted',check(t)))
for r in res: print(r)
