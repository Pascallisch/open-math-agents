"""Build independent smooth-core boxes for an odd target and two exterior prime powers."""
from fractions import Fraction as F
from functools import cache
from math import prod,gcd
from pathlib import Path
import sys
P=(3,5,7,11,13,17,19,23,29,31)
def roots(E):
    assert E>0
    step=2 if E%2 else 1
    rows=[]
    @cache
    def omit(h):
        bits=1
        for d in range(1,E+1):
            if h%d==0:bits|=bits<<d
        return (bits>>E)&1
    def walk(n,s,U,axes,locked,exps):
        if s>=2*n or E%gcd(n,locked) or U*37*41<=2*36*40 or omit(n) or (E%4==0 and locked%4==0):return
        if U<2 and (4/(2-U)<1000000 or not axes):
            rows.append((n,s,U.numerator,U.denominator,locked,*exps,sum(1<<i for _,i in axes)));return
        assert axes
        power,j=min(axes);p=P[j];rest=tuple(z for z in axes if z[1]!=j)
        block=(power-1)//(p-1)
        walk(n,s,U*F(power-1,power),rest,locked*block,exps)
        raised=list(exps);raised[j]+=step
        v=p**step
        walk(n*v,(s//block)*((power*v-1)//(p-1)),U,rest+((power*v,j),),locked,raised)
    walk(1,1,prod(F(p,p-1) for p in P),tuple((p,i) for i,p in enumerate(P)),1,[0]*10)
    rows.sort(key=lambda r:F(r[2],r[3]))
    return rows
if __name__=='__main__':
    for arg in sys.argv[1:]:
        E=int(arg);r=roots(E);p=Path(__file__).with_name(('square-input-' if E%2 else 'even-input-')+arg+'.tsv')
        p.write_text(''.join(' '.join(map(str,row))+'\n' for row in r))
        print(E,len(r),max(((4*row[3]-1)//(2*row[3]-row[2]) for row in r),default=0),flush=True)
