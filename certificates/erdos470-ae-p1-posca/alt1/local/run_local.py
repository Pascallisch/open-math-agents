import sys, json; sys.path.insert(0,'.'); sys.path.insert(0,'../replay')
from localsolv import *
import replay_b1 as R
A,s,D=R.A,R.s,R.D
pairs=[[2,2],[2,3],[2,4],[2,5],[3,2],[3,3],[3,4],[3,5],[4,2],[5,2],[6,2]]
mods=primes(2000)+[4,8,16,32,9,27,81,243,25,125,625,49,343,121,1331,169,2197,289,361,529]
res={}
for a,c in pairs:
    obs=[]; dens=[]
    for m in mods:
        n,nq,nu=counts(A%m,s%m,6%m,a,c,m)
        if n==0: obs.append(m)
        if nq<nu: dens.append((m,nq,nu))
    res[str((a,c))]=dict(obstructed_mod=obs,restricted_q_classes=dens[:12],n_restricted=len(dens))
    print((a,c),'OBSTRUCTION' if obs else 'locally solvable at all tested moduli',obs,'| moduli with restricted q-classes:',len(dens),dens[:6],flush=True)
json.dump(res,open('run_local.json','w'))
