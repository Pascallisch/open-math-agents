"""Independent exponent bisection and exact saturated prime intervals."""
from functools import lru_cache
from math import prod,gcd
from collections import Counter
from sympy import primerange,factorint,isprime
from bisect import bisect
import json,sys

@lru_cache(None)
def exponents(p,e):
    return (e+1)%3!=0 if p%3==1 else e%2==0


def census(k,P):
    ps=list(map(int,primerange(5,P+1)))
    st=Counter();solutions=[]
    # Each item is (p,e,p^e,S_e); E contains only unresolved exponents.
    def go(h,s,E,left,cursor):
        st['visited']+=1
        n=h*prod(row[2] for row in E);S=s*prod(row[3] for row in E)
        defect=3*n-2*S
        if not left and n>1 and abs(defect)==1:
            print('ALERT SIGNED EQUATION',n,defect,flush=True);raise RuntimeError(n)
        if defect<=0:return
        if not E and not left:
            st['checked']+=1
            return
        if left==1 and not E:
            lo=max(5,(3*h-2)//defect);hi=(3*h-1)//defect
            for p in range(lo+(lo%2==0),hi+1,2):
                if (cursor and p<=ps[cursor-1]) or h%p==0 or not isprime(p):continue
                K=3*h-defect*p
                for sign in (-1,1):
                    value,remainder=divmod(defect-sign,K)
                    if remainder or not value:continue
                    power=1;e=1
                    while power<value:power=p*power+1;e+=1
                    if power==value:
                        N=h*p**e;assert 3*N-2*s*((p**(e+1)-1)//(p-1))==sign
                        print('ALERT SIGNED EQUATION',N,sign,flush=True);raise RuntimeError(N)
            st['terminal']+=1;return
        U=2*s*prod(p for p,e,w,F in E)
        V=3*h*prod(p-1 for p,e,w,F in E)
        assert U!=V
        near_terminal=(U<V and left==1 and V//(V-U)>5000)
        if near_terminal:
            near_lo=max(5,2*S//defect-1,ps[cursor-1]+1 if cursor else 5)
            near_hi=(V-1)//(V-U)
            st['largest_terminal_cap']=max(st['largest_terminal_cap'],near_hi)
            if near_hi-near_lo<=64:
                st['short_terminal_ranges']+=1
                for p in range(near_lo+(near_lo%2==0),near_hi+1,2):
                    if not isprime(p) or s%p==0:continue
                    e=1 if p%3==1 else 2;w=p**e
                    go(h,s,E+[(p,e,w,(p*w-1)//(p-1))],0,0)
                return
        if U>V or near_terminal:
            # Choose the coordinate with largest relative tail.
            pos=min(range(len(E)),key=lambda i:E[i][0]*E[i][2])
            p,e,w,F=E[pos]
            rest=E[:pos]+E[pos+1:]
            if gcd(F,h*prod(i[0] for i in rest))==1:
                go(h*w,s*F,rest,left,cursor)
            while True:
                e+=1;w*=p;F=F*p+1
                if exponents(p,e):break
            go(h,s,rest+[(p,e,w,F)],left,cursor)
            return
        if left==0:return
        # Exact many-prime Bernoulli-free cap: U/(V) * (p/(p-1))^left >1.
        lo,hi=1,(left*V-1)//(V-U)+1
        while hi-lo>1:
            pp=(lo+hi)//2
            if U*pp**left>V*(pp-1)**left:lo=pp
            else:hi=pp
        if lo>P:
            raise ValueError(('incomplete',lo,E,h,left))
        st['largest_next_cap']=max(lo,st['largest_next_cap'])
        for i in range(cursor,bisect(ps,lo)):
            p=ps[i]
            if s%p==0:continue
            e=1
            while not exponents(p,e):e+=1
            w=p**e
            go(h,s,E+[(p,e,w,(p*w-1)//(p-1))],left-1,i+1)
    go(1,1,[],k,0)
    return dict(k=k,stats=st,solutions=solutions)
if __name__=='__main__':print(json.dumps([census(k,int(sys.argv[2])) for k in range(1,int(sys.argv[1])+1)]))
