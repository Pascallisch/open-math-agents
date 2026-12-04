"""Search 5X−4σ(X)=1 and −5 by ordered prime bases, exact integer products only."""
from functools import cache
from pathlib import Path
from collections import Counter
import sys,json
from sympy import nextprime,isprime

@cache
def successor(p):
    q=int(nextprime(p))
    return successor(q) if q in {2,3,5,7,11,29} else q

def admissible_pair(h,p):
    return p not in {2,3,5,7,11,29} and not ((p==13 and h%17==0) or (p==17 and h%13==0))

def run(limit, known, first=None):
    stats=Counter(); solutions=[]
    def visit(h,s,last):
        d=5*h-4*s
        if d<=0:return
        stats['prefixes']+=1
        if h>known:
            # Leave one unconstrained fresh, larger prime power.
            for target in (1,-5):
                budget=d-target
                if budget<=0:continue  # d=target=1 would require the forbidden prime p=5h
                lower=max(last+1,(4*s+target+d-1)//d)
                upper=min((5*h-1)//d,limit//h)
                for p in range(lower, upper+1):
                    if p<13 or not admissible_pair(h,p) or not isprime(p):continue
                    residue=5*h-d*p
                    if budget%residue:continue
                    geom=budget//residue
                    power=p
                    while geom>1 and geom%p==1:
                        geom=(geom-1)//p;power*=p
                    if geom==1 and h*power<=limit:
                        solutions.append((h,p,power,target,h*power))
                        stats['solutions']+=1
        # A descendant of this node must use at least two additional distinct primes.
        p=successor(last)
        while p*p<=limit//h:
            if not admissible_pair(h,p):
                p=successor(p);continue
            # Maximum raw index of any completion with all new primes >=p.
            # k distinct primes cost at least their first k consecutive primes.
            numerator=denominator=1;q=p
            while numerator*q <=limit//h:
                numerator*=q;denominator*=q-1;q=successor(q)
            if 4*s*numerator*p < (5*h*p-1)*denominator:break
            if h!=1 or first is None or first==p:
                power=p;geom=1+p;following=successor(p)
                while h*power*following<=limit:
                    if known and power*(known+1)>limit:break
                    visit(h*power,s*geom,p)
                    power*=p; geom=geom*p+1
            p=successor(p)
    visit(1,1,11)
    return dict(limit=limit,known=known,first=first,stats=stats,solutions=solutions)

if __name__=='__main__':
    out=run(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else None)
    print(json.dumps(out),flush=True)
    if out['solutions']:
        Path(__file__).with_name('ALERT-height.json').write_text(json.dumps(out))
