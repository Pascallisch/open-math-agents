# Signed: Thing 2. Exact fixed-deficiency strip, Python 3 standard library.
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt

def sig(p,e):return (p**(e+1)-1)//(p-1)
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def solve():
    N0=77*9*13*17
    assert F(144,77)*F(31,30)**2 < F(2)-F(6,N0)
    assert F(1248,693)*F(13,12)<F(153,77)
    assert 2*27027-96*sig(3,3)*sig(13,1)==294
    assert 96*sig(3,4)*sig(13,1)>2*77*3**4*13
    assert 96*sig(3,3)*sig(13,2)>2*77*3**3*13**2
    assert 96*sig(3,2)*F(13,12)<2*77*9-6
    # u=13, a=3,b=1 is deficient by 294; H=77*3^a*u^b is deficient
    # because P is deficient and proper multiples increase index.
    supports=roots=nodes=leaves=0
    hits=[]
    for u in (13,17,19,23,29):
        for v in range(u+2,184,2):
            if not prime(v):continue
            if F(144*u*v,77*(u-1)*(v-1))<F(2)-F(6,77*9*u*v):continue
            supports+=1
            P=(3,u,v)
            states=[([2,1,1],[True,False,False]),([3,1,1],[True,True,False])] if u==13 else [([2,1,1],[False]*3)]
            for es,fixed in states:
                roots+=1
                def dfs():
                    nonlocal nodes,leaves
                    nodes+=1
                    xs=[p**e for p,e in zip(P,es)]
                    N=77*prod(xs);S=96*prod(sig(p,e) for p,e in zip(P,es))
                    if S>=2*N:return
                    free=[i for i in range(3) if not fixed[i]]
                    if not free:
                        leaves+=1
                        if S==2*N-6:hits.append((P,tuple(es),N))
                        return
                    U=F(96,77)*prod(F(P[i],P[i]-1) if i in free else F(sig(P[i],es[i]),xs[i]) for i in range(3))
                    if U<F(2)-F(6,N):return
                    i=min(free,key=lambda j:(es[j],j))
                    fixed[i]=True;dfs();fixed[i]=False
                    es[i]+=1;dfs();es[i]-=1
                dfs()
    print('supports, roots, nodes, exact leaves',supports,roots,nodes,leaves,'deficiency-six hits',hits)
    assert not hits
if __name__=='__main__':solve()
