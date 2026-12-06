"""No factoring and no branch ordering trusted: independently check certificates."""
from math import gcd,prod
from pathlib import Path
import json
H=3*10**32
def key(x):return (x['p'],x['q'],x['r'])
need={}
for line in Path('independent-second-frontier.ndjson').open():
    a=json.loads(line)
    assert key(a) not in need
    need[key(a)]=a
assert len(need)==3264
seen=set(); unresolved=[]; short=fp=slots=0
smallprime={2}
for line in Path('early-second-factors-3e32.ndjson').open():
    a=json.loads(line);k=key(a)
    assert k in need and k not in seen
    seen.add(k)
    b=need[k]
    M=105*169*prod(k)
    S=(208*169-16)*prod(p+1 for p in k)
    D=(2*M-S)//6;s=S//6
    assert gcd(2*M,S)==6 and D>0
    Dtotal=(M//3)*s+D
    assert Dtotal==a['resultant'] and a['slots']==int(b['fine'])
    if a['status']=='open':
        unresolved.append(k)
        continue
    assert a['status']=='exact' and not a['candidates']
    C=a['certificates'];V={2}
    def certified(N):
        if N in V:return
        c=C[str(N)]
        f,z=c['factors'],c['base']
        assert 1<z<N and f and len({p for p,e in f})==len(f)
        assert prod(p**e for p,e in f)==N-1 and pow(z,N-1,N)==1
        for p,e in f:
            assert 2<=p<N and e>0
            certified(p)
            assert gcd(pow(z,(N-1)//p,N)-1,N)==1
        V.add(N)
        smallprime.add(N)
    F=a['factors']
    assert len({p for p,e in F})==len(F) and prod(p**e for p,e in F)==Dtotal
    divs={1}
    for p,e in F:
        assert e>0
        certified(p)
        divs={u*p**i for u in divs for i in range(e+1)}
    lo,hi=map(int,(b['lo'],b['hi']))
    checks=0
    for z in divs:
        if z*z>=Dtotal:continue
        checks+=1
        y=Dtotal//z
        if (z+s)%D or (y+s)%D:continue
        u,v=(z+s)//D,(y+s)//D
        if k[2]<u<v and lo<=u<=hi and u%2 and v%2 and M*u*v>H:
            assert 2*M*u*v-S*(u+1)*(v+1)==6
            raise ValueError(('Unresolved integer pair',k,u,v))
    assert checks==a['small_divisors']
    fp+=1; short+=checks;slots+=a['slots']
print('expected',len(need),'seen',len(seen),'exact',fp,'unresolved',len(unresolved),'unreceived',len(need)-len(seen))
print('recursive prime proofs',len(smallprime),'short divisors checked',short,'virtual slots',slots)
if unresolved:
    print('open state keys',unresolved)
    Path('second-open-keys.json').write_text(json.dumps(unresolved)+'\n')
if set(seen)!=set(need) or unresolved:
    raise SystemExit(2)
assert fp==len(need) and slots==6206742495991
print('second early lane complete at the independently rebuilt endpoints')
