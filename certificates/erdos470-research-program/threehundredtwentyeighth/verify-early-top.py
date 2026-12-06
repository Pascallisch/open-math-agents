"""Independent check of the portable top-state factor certificates, no factoring."""
import json
from math import gcd,prod
from pathlib import Path
rows=json.loads(Path('early-crt-top-factor-3e32.json').read_text())
src={i:(k,a) for k,i,a in json.loads(Path('early-crt-top-3e32.json').read_text())}
assert len(rows)==len(src)==30
closed=total=short=0
for r in rows:
    assert r['status']=='exact'
    n=r['resultant']; V={2}
    k,a=src[r['line']]
    assert k==r['slots']
    p,q,h=(r[u] for u in ('p','q','r'))
    assert [p,q,h]==[a[t] for t in ('p','q','r')]
    m=105*169*p*q*h; s=(208*169-16)*(p+1)*(q+1)*(h+1)
    assert gcd(2*m,s)==6
    D=(2*m-s)//6; S=s//6
    assert D>0 and n==m//3*S+D
    def proof(i):
        if i in V:return
        c=r['certificates'][str(i)]
        bz=c['base'];f=c['factors']
        assert 1<bz<i and f and prod(p**a for p,a in f)==i-1 and pow(bz,i-1,i)==1
        assert len({p for p,a in f})==len(f)
        for p,a in f:
            assert 2<=p<i and a>0
            proof(p)
            assert gcd(pow(bz,(i-1)//p,i)-1,i)==1
        V.add(i)
    factors=r['factors'];z={1}
    assert prod(p**a for p,a in factors)==n
    for p,b in factors:
        proof(p)
        z={q*p**e for q in z for e in range(b+1)}
    cut=[q for q in z if q*q<n]
    assert len(cut)==r['small_divisors']
    lo,hi=map(int,(a['lo'],a['hi']))
    assert not r['candidates']
    for f in cut:
        g=n//f
        if (f+S)%D or (g+S)%D:continue
        u,v=(f+S)//D,(g+S)//D
        assert not (lo<=u<=hi and u+2<=v and u%2 and v%2 and m*u*v>3*10**32)
    closed+=1;total+=k;short+=len(cut)
print(closed,'fully certified states;',short,'small divisors;',total,'virtual slots bypassed')
