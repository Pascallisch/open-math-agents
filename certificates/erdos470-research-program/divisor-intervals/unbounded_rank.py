"""Exhaust both 22-prime supports for 48 sigma(U) = 55 U + 23."""
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name('minrank.py')))

def solve(qs):
    forbidden=prod(qs)*55*23
    @lru_cache(None)
    def next_term(p,e):
        while True:
            n=p**e
            s=(p*n-1)//(p-1)
            if gcd(s,forbidden)==1:
                return (p,e,n,s)
            e+=1
    initial=tuple(next_term(p,1) for p in qs)
    # At each node, n,s are its full finite minimum; c/d is its upper index.
    stack=[(initial,prod(t[2] for t in initial),prod(t[3] for t in initial),prod(qs),prod(p-1 for p in qs))]
    nodes=divisions=highest=0
    while stack:
        terms,n,s,c,d=stack.pop()
        nodes+=1
        if nodes%2000000==0:
            print('progress',qs[-1],nodes,'stack',len(stack),'largest floor',highest,flush=True)
        if 48*s==55*n+23:
            raise ArithmeticError(('candidate', n))
        if 48*s>55*n+23 or 48*c<=55*d:
            continue
        if len(terms)==1:
            p,e,pe,gs=terms[0]
            v=base['finish'](n//pe,s//gs,p)
            divisions+=1
            if v is not None and v>=e:
                raise ArithmeticError(('candidate',n//pe*p**v))
            continue
        i=min(range(len(terms)),key=lambda i:terms[i][0]*terms[i][2])
        p,e,pow0,gs=terms[i]
        t=next_term(p,e+1)
        highest=max(highest,t[1])
        before,after=terms[:i],terms[i+1:]
        stack.append((before+(t,)+after,n//pow0*t[2],s//gs*t[3],c,d))
        stack.append((before+after,n,s,c//p*gs,d//(p-1)*pow0))
    print('complete',qs[-1],'nodes',nodes,'terminal inversions',divisions,'maximum exponent floor',highest,'solutions 0',flush=True)


if __name__=='__main__':
    import sys
    for qs in base['supports']():
        if int(sys.argv[1])==qs[-1]:solve(qs)
