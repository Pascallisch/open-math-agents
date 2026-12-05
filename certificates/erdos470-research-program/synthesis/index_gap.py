"""Existential interval check in the compact space of odd 31-smooth square indices."""
from math import prod
from smooth_square import P
def test(Q,E=None):
    stack=[(1,1,tuple((p,1) for p in P))]
    visited=0
    while stack:
        n,s,blocks=stack.pop()
        visited+=1
        low=n*prod(x for p,x in blocks)
        s_low=s*prod((p*x-1)//(p-1) for p,x in blocks)
        if E:
            reach=1
            for d in range(1,E+1):
                if low%d==0: reach |= reach<<d
            if reach>>E & 1: continue
        if s_low>=2*low:
            continue
        upper=s*prod(p for p,x in blocks)
        den=n*prod(p-1 for p,x in blocks)
        if upper*Q**2 <= 2*den*(Q-1)**2:
            continue
        if s_low*Q**2>2*low*(Q-1)**2:
            return visited,low
        if not blocks:
            raise AssertionError('inconsistent point')
        p,x=min(blocks,key=lambda pair:prod(pair))
        rest=tuple(b for b in blocks if b!=(p,x))
        stack.append((n,s,rest+((p,x*p*p),)))
        stack.append((n*x,s*((p*x-1)//(p-1)),rest))
    return visited,None
if __name__=='__main__':
    for q in [524287,2**20,2**24,2**28,2**32,2**36,2**40,2**50,2**60]:
        print(q,*test(q))
