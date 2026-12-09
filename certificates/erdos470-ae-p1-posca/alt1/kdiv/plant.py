"""Planted control for hg_cover: N = L(q0) * cofactor (cofactor coprime to D', sized like N_1), q0 at several offsets incl. deep in range."""
import sys, random; sys.path.insert(0,'.')
from kdiv import *
random.seed(9); b=1
A,s,D,p1,qmax,L=setup(b)
N1=2*A*s-D
ok=0; n=0
for off in [7, 5*10**4, 3*10**9, 10**15, int(qmax-p1-5)]:
    q0=next_prime(p1+off)
    if q0>qmax:
        q0=qmax
        while not is_prime(q0): q0-=1
        print("(offset beyond qmax: using largest prime <= qmax)")
    cof=next_prime(N1//L(q0)+random.randint(1,10**6))
    N=L(q0)*cof
    f,info=hg_cover(N,D,A,p1,qmax)
    n+=1; ok+= int(q0) in f
    print('planted q0-p1=%.3e'%float(q0-p1),'found',int(q0) in f,'all found',[int(x-p1) for x in f],info,flush=True)
print('planted recovered',ok,'/',n)
