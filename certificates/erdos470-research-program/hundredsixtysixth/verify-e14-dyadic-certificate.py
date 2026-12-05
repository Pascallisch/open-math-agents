"""An integer-only coverage checker, not the producer's branch-selection algorithm."""
from pathlib import Path
from math import prod
import json
P=(5,7,89,97); low=(2,4,2,4)
N=10000
mark=bytearray(b'\1')*(N+1); mark[:2]=b'\0\0'
for p in range(2,101):
    if mark[p]:
        mark[p*p::p]=b'\0'*((N-p*p)//p+1)
J=json.loads(Path(__file__).with_name('e14-dyadic-supplier-all-classes.json').read_text())
def value(ps,es):
    num=den=1
    for p,e in zip(ps,es):
        if e is None:num*=p; den*=p-1
        else:num*=sum(p**i for i in range(e+1));den*=p**e
    return num,den
def replay(r,q,rep,rows):
    ps=(*P,r) if rep else P
    es=(*low,3) if rep else low
    if q is not None:ps=(*ps,q);es=(*es,3)
    start=tuple((e,True) for e in es)
    it=iter(rows); peak=None
    def go(axes):
        nonlocal peak
        row=next(it);assert tuple(tuple(y) for y in row['cell'])==axes
        xs=[e for e,_ in axes]; ls,ln=value(ps,xs)
        us,un=value(ps,[None if free else e for e,free in axes])
        if not rep:
            ls*=r+1;ln*=r;us*=r+1;un*=r
        why=row['reason']
        if why=='split':
            i=row['axis'];e,free=axes[i];assert free
            step=4 if q is not None and i==len(ps)-1 else 2
            go(axes[:i]+((e,False),)+axes[i+1:])
            go(axes[:i]+((e+step,True),)+axes[i+1:])
        elif why=='upper below':
            assert 2*us<3*un
            if peak is None or us*peak[1]>un*peak[0]:peak=(us,un)
        elif why=='already above':
            assert q is None and 2*ls>3*ln
        elif why=='true excess too large':
            assert q is not None and 2*ls-3*ln>7
        elif why=='fixed exact nonmatch':
            assert q is not None and not any(free for _,free in axes) and 2*ls-3*ln!=7
        else:raise ValueError(why)
    go(start)
    assert next(it,None) is None
    return peak
summary=[0,0,0,0]
assert {(g['q mod 7'],g['q mod 8']) for g in J}=={(u,v) for u in (1,6) for v in (1,3,5,7)}
assert len(J)==8
for group in J:
    u=group['q mod 7'];v=group['q mod 8'];q0=group['min_q']
    first=next(q for q in range(17,N+1) if mark[q] and q%3==q%5==1 and q%7==u and q%8==v)
    assert first==q0 and first%840==group['residue']
    S,D=value((*P,q0),(None,)*5)
    SN,DN=value(P,low)
    # r−1 < 2S/(3D−2S). Keep the minimum finite prefix test as a separate filter.
    assert 3*D>2*S and 2*S<10000*(3*D-2*S)
    rs=[r for r in range(17,N+1) if mark[r] and r not in P and r%3==1 and r%8==3*v%8
        and (r-1)*(3*D-2*S)<2*S and all((r+1)%p for p in P) and 2*SN*(r+1)<3*DN*r]
    assert rs==group['r_values']
    prefixes=group['prefixes'];terminals=group['terminals']
    assert len(prefixes)==2*len(rs)
    assert {(a['r'],a['repeated']) for a in prefixes}=={(r,b) for r in rs for b in (False,True)}
    expected=set()
    for a in prefixes:
        r=a['r']; rep=a['repeated']
        peak=replay(r,None,rep,a['trace'])
        if peak is None:continue
        s,n=peak;assert 3*n < N*(3*n-2*s)
        expected.update((r,q,rep) for q in range(q0,N+1,840)
                        if q not in (*P,r) and mark[q] and q*(3*n-2*s)<3*n)
    assert len(terminals)==len(expected)
    assert {(b['r'],b['q'],b['repeated']) for b in terminals}==expected
    for b in terminals:
        replay(b['r'],b['q'],b['repeated'],b['trace'])
    out=(len(rs),len(terminals),sum(len(x['trace']) for x in prefixes),sum(len(x['trace']) for x in terminals))
    summary=[sum(x) for x in zip(summary,out)]
    print(u,v,out)
assert summary==[26,72,92,318]
print('Verified all serialized interval partitions and endpoints',summary)
