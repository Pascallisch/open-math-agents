"""Partition every odd 31-smooth square by its even exponents. Integer endpoints."""
from math import prod
P=(3,5,7,11,13,17,19,23,29,31)
def run():
    stack=[(1,1,tuple((p,1) for p in P))]
    visited=0
    hits=[]
    while stack:
        n,s,open_blocks=stack.pop()
        visited+=1
        # n,s incorporate fixed blocks only. A pair (p,x) has p^e >= x.
        lo=n*prod(x for p,x in open_blocks)
        sigma_lo=s*prod((p*x-1)//(p-1) for p,x in open_blocks)
        if sigma_lo>=2*lo:
            continue
        num=s*prod(p for p,x in open_blocks)
        den=n*prod(p-1 for p,x in open_blocks)
        if (2*den-num)*lo>9*den:
            continue
        if not open_blocks:
            hits.append((n,2*n-s))
            continue
        p,x=min(open_blocks,key=lambda b:b[0]*b[1])
        rest=tuple(b for b in open_blocks if b!=(p,x))
        stack.append((n*x,s*((p*x-1)//(p-1)),rest))
        stack.append((n,s,rest+((p,x*p*p),)))
    print('boxes',visited,'hits',sorted(hits))
if __name__=='__main__':
    run()
