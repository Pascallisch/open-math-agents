"""Search actual prime seeds for exact three-prime completions in two deficiency intervals."""
from math import gcd,isqrt,prod
from collections import Counter
from flint import fmpz
import sys
A=21685120
B=21686049
def extend(seed,xlimit,jlimit):
    p,q,r=seed
    a=B*p*q*r;b=A*(p+1)*(q+1)*(r+1);d=a-b
    assert all(fmpz(t).is_prime() for t in seed) and p<q<r and gcd(a,b)==1 and d>0
    low=max(r+1,b//d+1);low+=(1-low)%6
    c=Counter()
    for u in range(low,(b+xlimit)//d+1,6):
        au=a*u;bu=b*(u+1)
        if gcd(au,bu)!=1 or not fmpz(u).is_prime():continue
        c['prime u']+=1
        x=au-bu;K=au*bu-x
        assert 0<x<=xlimit
        bottom=max(u+1,bu//x+1);bottom+=(1-bottom)%6
        j0=x*bottom-bu;cap=min(jlimit,isqrt(K-1))
        if j0>cap:continue
        c['j tested']+=(cap-j0)//(6*x)+1
        for j in range(j0,cap+1,6*x):
            if K%j:continue
            w,rem=divmod(bu+K//j,x)
            if rem or w%6!=1:continue
            v=(bu+j)//x
            assert u<v<w and au*v*w+1==bu*(v+1)*(w+1)
            c['integral completions']+=1
            if fmpz(v).is_prime() and fmpz(w).is_prime():
                allprimes=seed+(u,v,w)
                n=3*B*prod(allprimes);sig=6*A*prod(t+1 for t in allprimes)
                assert sig==2*n+6
                raise ArithmeticError(('odd weird witness',n,allprimes))
    print('seed',seed,'three-prime deficit',d,'x through',xlimit,'j through',jlimit,'counts',dict(c),flush=True)
def emit_rows():
    a=498377838675786207060915531
    b=498377838675786207060531200
    d=a-b
    xcap=10**12
    jcap=10**16
    first=b//d+1
    for u in range(first+(1-first)%6,(b+xcap)//d+1,6):
        au=a*u;bu=b*(u+1)
        if gcd(au,bu)!=1 or not fmpz(u).is_prime():continue
        x=au-bu;K=au*bu-x
        v=max(u+1,bu//x+1);v+=(1-v)%6
        j=x*v-bu;end=min(jcap,isqrt(K-1))
        if j<=end:print(u,x,bu,K,j,end)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:]==['--rows']:emit_rows()
    else:extend((23761,1327561,728549539),100000000000,10000000000000)
