"""Independently solve the full two-new-base excess equation on each kernel row."""
from collections import Counter
from math import gcd, prod
from pathlib import Path
import json
from sympy import factorint, isprime, nextprime, primerange

def even_power(value, p):
    if value < p*p:
        return False
    e = 0
    while value % p == 0:
        value //= p
        e += 1
    return value == 1 and e % 2 == 0

def search(a, m, excess, report):
    assert 0 < excess < m and m < 2*a
    hits = set()
    q = 3
    while m*q*q > 2*a*(q-1)**2:
        if a % q:
            K = 2*a*(q-1)-m*q
            assert K != 0
            if K < 0:
                x = q*q
                while K*x+m > 0:
                    d = (K*x+m)//(q-1)
                    report['finite_first_powers'] += 1
                    # (2ax - dr) S_(j-1)(r) = d + excess.
                    # For general positive shifts, try the entire necessary interval.
                    for r in primerange(max(q+1,(2*a*x-d-excess+d-1)//d),(2*a*x-1)//d+1):
                        r = int(r)
                        if a % r == 0: continue
                        coeff = 2*a*x-d*r
                        if (d+excess)%coeff: continue
                        y = 1+(r-1)*((d+excess)//coeff)
                        if even_power(y,r): hits.add((q,x,r,y))
                    x *= q*q
            else:
                for r in primerange(q+1,(2*a*(q-1)-1)//K+1):
                    r=int(r)
                    if not a%r: continue
                    h=m*q*r-2*a*(q-1)*(r-1)
                    assert h>0
                    report['limiting_pairs'] += 1
                    c=excess*(q-1)*(r-1)-m
                    limit=(m*(q+r)+max(c,0))//h
                    for p, other in ((q,r),(r,q)):
                        x=p*p
                        while x<=limit:
                            den=h*x-m*other
                            num=m*p*x+c
                            if den>0 and num%den==0 and even_power(num//den,other):
                                y=num//den
                                hits.add((q,x,r,y) if p==q else (q,y,r,x))
                            x*=p*p
        q = int(nextprime(q))
    for q,x,r,y in hits:
        assert gcd(a,q*r)==1 and m*((q*x-1)//(q-1))*((r*y-1)//(r-1))==2*a*x*y+excess
    return sorted(hits)

def main():
    here=Path(__file__).parent
    stats=Counter()
    hits=[]
    for line in (here/'accepted.tsv').read_text().splitlines():
        u,p=map(int,line.split())
        a=u*p*p
        m=prod(t+1 for t in factorint(u))*(p*p+1 if p!=1 else 1)
        result=search(a,m,2,stats)
        if result:hits.append((u,p,result))
        stats['rows']+=1
    controls=[]
    for a,q,x,r,y in ((451,3,9,5,25),(4589,3,81,5,25),(2585,3,9,29,841)):
        m=sum(d for d in range(1,a+1) if a%d==0)
        e=m*((q*x-1)//(q-1))*((r*y-1)//(r-1))-2*a*x*y
        assert 0<e<m and (q,x,r,y) in search(a,m,e,Counter())
        controls.append([a,q,x,r,y,e])
    print(json.dumps(dict(counts=dict(stats),hits=hits,positive_controls=controls),indent=2))
if __name__=='__main__':main()
