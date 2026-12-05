"""Cover the near-abundance window for arbitrary 31-smooth cores. Experimental."""
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod
from sys import argv
P=(3,5,7,11,13,17,19,23,29,31); Q=524309
def cover(E):
    stack=[(1,1,(),tuple((p,1) for p in P))]
    hit=[];vis=0
    while stack:
        base,sig,locked,left=stack.pop();vis+=1
        n=base*prod(x for p,x in left)
        if E%gcd(n,sig):continue
        mask=1
        for d in range(1,E+1,2):
            if n%d==0:mask|=mask<<d
        if mask>>E&1:continue
        low=sig*prod((p*x-1)//(p-1) for p,x in left)
        if low>=2*n:continue
        num=sig*prod(p for p,x in left)
        den=base*prod(p-1 for p,x in left)
        if num*Q**2<=2*(Q-1)**2*den:continue
        if low*Q**2>2*(Q-1)**2*n and num<2*den and all(x>1 for p,x in left):
            hit.append((n,low,num,den,locked,left));continue
        if not left:raise AssertionError()
        p,x=min(left,key=lambda t:prod(t))
        rest=tuple(t for t in left if t[0]!=p)
        stack.append((base*x,sig*((p*x-1)//(p-1)),locked+((p,x),),rest))
        stack.append((base,sig,locked,rest+((p,x*p),)))
    return vis,hit
if __name__=='__main__':
    for E in map(int,argv[1:]):
        vis,h=cover(E)
        sup=Counter(tuple(sorted(p for p,x in lock+left if x>1)) for n,s,a,b,lock,left in h)
        top=max(F(a,b) for n,s,a,b,lock,left in h)
        print(E,vis,len(h),len(sup),top,float(2/(2-top)),'largest support',max(map(len,sup)))
        print('common',sorted(set.intersection(*(set(k) for k in sup))), 'ranks', sorted(Counter(map(len,sup)).items()))
