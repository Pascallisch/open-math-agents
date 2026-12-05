# Control y=3003^2: exact old-divisor representations of 2g and the one-term template g+(g/m)T.
from sympy import divisors
y=3003**2; g=819; v=y//g
D=divisors(y)
def reach(target,cands):
    r={0:()}
    for c in cands:
        for s,t in list(r.items()):
            if s+c<=target and s+c not in r: r[s+c]=t+(c,)
    return r.get(target)
print('2g =',2*g,'representation',reach(2*g,[t for t in D if t<=2*g]))
for m in divisors(g)[1:]:
    T=reach(m,[t for t in divisors(m*v) if t<m])
    if T: print('template m=%d: m=%s, so 2g=%d+%s'%(m,'+'.join(map(str,T)),g,'+'.join(str(g//m*t) for t in T)))
