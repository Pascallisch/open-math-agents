"""Build explicit certificates using only the first two p-adic layers."""
from pathlib import Path
from functools import cache
import json

def divisors(n):
    factors=[]
    q=2
    while q*q<=n:
        e=0
        while n%q==0:
            n//=q
            e+=1
        if e:
            factors.append((q,e))
        q+=1
    if n>1:
        factors.append((n,1))
    ds=[1]
    for q,e in factors:
        ds=[d*q**i for i in range(e+1) for d in ds]
    return ds

def representation(n,p):
    h=n
    while h%p==0:
        h//=p
    E=sum(divisors(n))-2*n
    pool=sorted({scale*d for d in divisors(h) for scale in (1,p) if scale*d<n and scale*d<=E},reverse=True)
    suffix=[0]*(len(pool)+1)
    for i in reversed(range(len(pool))):
        suffix[i]=suffix[i+1]+pool[i]
    @cache
    def visit(i,goal):
        if goal==0:
            return ()
        if i==len(pool) or suffix[i]<goal:
            return None
        if pool[i]<=goal:
            used=visit(i+1,goal-pool[i])
            if used is not None:
                return (pool[i],)+used
        return visit(i+1,goal)
    cert=visit(0,E)
    assert cert and len(set(cert))==len(cert) and sum(cert)==E
    assert all(n%d==0 and 0<d<n for d in cert)
    return cert

if __name__=='__main__':
    path=Path(__file__).resolve().parent
    rows=json.loads((path/'census.json').read_text())['primitive']
    result={str(row['n']):representation(row['n'],row['p']) for row in rows}
    result['22365']=representation(22365,5)
    print(json.dumps(result,indent=1))
