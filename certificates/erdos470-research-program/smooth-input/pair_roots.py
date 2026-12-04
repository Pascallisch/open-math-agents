"""Independent ternary partition of deficient E=2 cores supporting two primes above 31."""
from fractions import Fraction as F
from math import prod,gcd
from pathlib import Path
import sys
P=(3,5,7,11,13,17,19,23,29,31)
rows=[]
def box(n,s,U,axes,locked,exps):
    if s>=2*n or gcd(n,locked)!=1 or U*37*41<=2*36*40:
        return
    if U<2 and 4/(2-U)<2400000:
        rows.append((n,s,U.numerator,U.denominator,locked,*exps,sum(1<<i for _,i in axes)));return
    assert axes
    v,i=min(axes);p=P[i];rest=tuple(z for z in axes if z[1]!=i)
    block=(v-1)//(p-1)
    box(n,s,U*F(v-1,v),rest,locked*block,exps)
    if locked%p==0:return
    one=list(exps);one[i]+=1
    s1=s//block*(p*block+1)
    box(n*p,s1,U*F(v*p-1,v*p),rest,locked*(p*block+1),one)
    one[i]+=1
    box(n*p*p,(s//block)*(p*(p*block+1)+1),U,rest+((p*p*v,i),),locked,one)
box(1,1,prod(F(p,p-1) for p in P),tuple((p,i) for i,p in enumerate(P)),1,[0]*10)
rows.sort(key=lambda r:F(r[2],r[3]))
Path(sys.argv[1]).write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
caps=[(4*r[3]-1)//(2*r[3]-r[2]) for r in rows]
print('rows, max smaller prime, sum of bounds',len(rows),max(caps),sum(caps))
