"""Exact census of the small-block alternatives in the cubefree proof."""
from fractions import Fraction
from math import isqrt
import json

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def run():
    rows = []
    primitive = []
    deficient_by_max = 0
    possible_minima = 0
    for p in range(3,225,2):
        if not prime(p):
            continue
        for e in (1,2):
            P = p**e
            if P >= 225:
                continue
            possible_minima += 1
            F = (p*P-1)//(p-1)
            hi = (2*P*F-1)//(2*P-F)
            groups = []
            for q in range(3,hi+1,2):
                if q == p or not prime(q):
                    continue
                group = [(q,j,q**j,(q**(j+1)-1)//(q-1)) for j in (1,2) if P<q**j<=hi]
                if group:
                    groups.append(group)
            suffix = [Fraction(1)] * (len(groups)+1)
            for i in reversed(range(len(groups))):
                _,_,b,s = groups[i][-1]
                suffix[i] = suffix[i+1] * Fraction(s,b)
            if F*suffix[0] <= 2*P:
                deficient_by_max += 1
                continue
            def visit(i,n,s,blocks):
                if s>2*n:
                    if all(s//v*((v-1)//b)<2*(n//b) for b,j,Q,v in blocks):
                        excess=s-2*n
                        below=[b for b,j,Q,v in blocks if excess<=s//v-n//Q]
                        proper_floor=s//F-n//P
                        primitive.append(dict(n=n,p=p,E=excess,selected_total=proper_floor,escaping=below))
                    return
                if i>=len(groups) or s*suffix[i] <= 2*n:
                    return
                visit(i+1,n,s,blocks)
                for b,j,Q,v in groups[i]:
                    visit(i+1,n*Q,s*v,blocks+[(b,j,Q,v)])
            before=len(primitive)
            visit(0,P,F,[(p,e,P,F)])
            rows.append([P,hi,len(primitive)-before])
    return dict(minima=possible_minima,deficient_by_max=deficient_by_max,surviving_rows=rows,primitive=sorted(primitive,key=lambda r:r['n']))

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
