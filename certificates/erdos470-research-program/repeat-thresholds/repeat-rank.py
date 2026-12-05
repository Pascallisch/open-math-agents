from math import gcd,isqrt,prod
from functools import lru_cache
import json,sys

@lru_cache(maxsize=None)
def prime(x):
    return all(x%i for i in range(3,isqrt(x)+1,2))

def search(k,budget,odd_only,floor):
    nodes=0
    def visit(P,n,d,previous,slots,t,chosen):
        nonlocal nodes
        nodes+=1
        if n>2*d:return chosen
        if not slots:return
        x=previous+2
        options=[]
        while True:
            while len(options)<slots:
                if prime(x) and ((t and not odd_only) or gcd(x+1,P)==1):
                    options.append(x)
                x+=2
            u=n*prod(q if j<t else q+1 for j,q in enumerate(options))
            v=d*prod(q-1 if j<t else q for j,q in enumerate(options))
            if u<=2*v:return
            p=options.pop(0)
            if gcd(p+1,P)==1:
                res=visit(P*p,n*(p+1),d*p,p,slots-1,t,chosen+[(p,False)])
                if res:return res
            if t and (not odd_only or gcd(p+1,P)==1):
                res=visit(P*p,n*p,d*(p-1),p,slots-1,t-1,chosen+[(p,True)])
                if res:return res
    res=visit(1,1,1,floor,k,budget,[])
    return nodes,res
if __name__=='__main__':
    floor=int(sys.argv[1]) if len(sys.argv)>1 else 1
    for odd_only,t in ((flag,i) for flag in (False,True) for i in range(8)):
        history=[]
        for k in range(1,70):
            used,w=search(k,t,odd_only,floor)
            history.append(used)
            if w:
                n=prod(p for p,_ in w)
                # Choose actual finite exponents with divisor sums prime to the whole support.
                exps=[]
                for p,r in w:
                    e=1
                    if r:
                        e=13 if odd_only else 12
                        while gcd((p**(e+1)-1)//(p-1),n)>1:e+=2
                    exps.append(e)
                N=prod(p**e for (p,_),e in zip(w,exps))
                S=prod((p**(e+1)-1)//(p-1) for (p,_),e in zip(w,exps))
                assert S>2*N and gcd(N,S)==1
                print(json.dumps(dict(prime_floor_exclusive=floor,odd_only=odd_only,budget=t,min_rank=k,nodes=history,bases=[p for p,_ in w],exponents=exps)))
                break
