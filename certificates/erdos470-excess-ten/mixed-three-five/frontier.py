"""Finite first-prime screening using the maximum compatible Euler product."""
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofactor import P

def best(chosen,k,banned=(),trace=False):
    s=prod(q+1 for q in chosen);m=prod(chosen);left=k-len(chosen)
    eligible=(p for p in P if p>max(chosen,default=7) and p not in banned and gcd(m,p+1)==1 and s*(p+1)%25)
    smallest=[next(eligible) for j in range(left)]
    if s%5 and not any((p+1)%5==0 for p in smallest):
        smallest[-1]=next(p for p in eligible if (p+1)%5==0)
    comb=list(chosen)+smallest
    if 5*prod(p+1 for p in comb)<=6*prod(comb):return None
    conflicts=[(p,q) for i,p in enumerate(smallest) for q in smallest[i+1:] if (q+1)%p==0 or ((p+1)%5==0 and(q+1)%5==0)]
    if not conflicts:return comb
    a,b=conflicts[0]
    return best(chosen,k,banned+(b,)) or best(chosen,k,banned+(a,))

def prefixes(k,depth):
    def visit(ch):
        if len(ch)==depth:
            print(k,ch,'optimistic completion',best(ch,k));return
        last=ch[-1] if ch else 7;m=prod(ch);s=prod(p+1 for p in ch)
        for i,p in enumerate(P):
            if p<=last:continue
            r=k-len(ch);q=P[i:i+r];assert len(q)==r
            if 5*s*prod(v+1 for v in q)<=6*m*prod(q):break
            if gcd(m,p+1)>1 or s*(p+1)%25==0:continue
            if best(ch+(p,),k):visit(ch+(p,))
    visit(())

if __name__=='__main__':prefixes(*map(int,sys.argv[1:]))
