"""S_m(a,c,d) = {((x+y-1) mod m, x*y mod m) : x,y units mod m, F(x,y) ≡ 0 (mod m)}, F = 2A x^a y^c - s σ(x^a) σ(y^c) - d.
Every solution (q,R) (primes > m) has (u,v) = (q+R-1, qR) with (u mod m, v mod m) in S_m."""
import numpy as np, sys
from math import gcd
sys.path.insert(0,'../crt'); from qsieve import pwv, sgv
def Sm(A,s,d,a,c,m):
    r=np.arange(m,dtype=np.int64); un=np.array([gcd(int(t),m)==1 for t in r]); r=r[un]
    F=(np.outer((2*A%m)*pwv(r,a,m)%m,pwv(r,c,m))%m - np.outer((s%m)*sgv(r,a,m)%m,sgv(r,c,m))%m - d%m)%m
    i,j=np.nonzero(F==0); x=r[i]; y=r[j]
    code=np.unique(((x+y-1)%m)*m + (x*y)%m)
    return code   # encoded u*m+v
if __name__=='__main__':
    sys.path.insert(0,'../local2'); from scan import core
    A,s,D,_=core(1)
    for a,c in [(2,3),(3,2)]:
        row=[]
        for m in [3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,37,41,43,47]:
            n=len(Sm(A,s,6,a,c,m)); row.append((m,n,round(n/m,2)))
        print((a,c),'(m,|S_m|,|S_m|/m):',row)
