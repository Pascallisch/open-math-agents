"""Direct check of transported plan tiling and counters, not arithmetic completeness."""
import re,json
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent.parent/'twohundredeightyfifth'/'incoming'/'thing2'/'cap211'
def S(n):return (root/n).read_text()
def scopes(n):return [tuple(map(int,s.split())) for s in S(n).splitlines()]
def contiguous(z,a,b=None):
    z=sorted(z)
    assert z and z[0][0]==a and (b is None or z[-1][1]==b)
    assert all(v==0 or v>=u for u,v in z)
    assert all(v+1==u for (_,v),(u,_) in zip(z,z[1:]))
def scope_tree(rows,finite):
    pairs=defaultdict(lambda:defaultdict(list))
    for a,b,c,d,e,f in rows:pairs[a,b][c,d].append((e,f))
    contiguous(pairs,224,0)
    seen=set()
    for (a,b),ms in pairs.items():
        if (0,0) in ms:
            assert dict(ms)=={(0,0):[(0,0)]}
            continue
        assert a==b
        contiguous(ms,a+2,0)
        for (c,d),ws in ms.items():
            if ws==[(0,0)]:continue
            assert c==d
            end=finite.get((a,c))
            contiguous(ws,c+2,None if end==-1 else end or 0)
            if (a,c) in finite:seen.add((a,c))
    if finite:assert seen==set(finite)
def combine(rows,prefix,kind):
    assert len(rows)==len(set(rows))
    out=0
    for row in rows:
        raw=prefix+'-'.join(map(str,row))
        assert S(raw+'.done').strip()=='0'
        z=S(raw+'.out').strip()
        if kind=='gmp':
            m=re.fullmatch(r'DONE 223 supports=(\d+) core_boxes=(\d+) solve_boxes=(\d+) ceiling_boxes=(\d+) hits=0',z)
            assert m;out+=int(m[1])
        if kind=='ordinary':
            a,b=map(json.loads,z.splitlines())
            assert a['p']==223 and b['goal']==5 and a['coreSupports']==b['coreSupports'] and not a['found'] and not b['found']
            out+=b['coreSupports']
    return out
gmp=scopes('rank13-gmp-223-plan.txt')
gmp_finite={(a,c):-1 for a,b,c,d,e,f in gmp if f!=0}
scope_tree(gmp,gmp_finite)
assert len(gmp)==152 and combine(gmp,'rank13-gmp-223-s-','gmp')==17360672
ordinary=scopes('rank13-alternate-223-rebalanced-plan.txt')
hot={tuple(map(int,ln.split()[0].split('-'))) for ln in S('rank13-223-high-select.txt').splitlines()}
scope_tree(ordinary,{k:7999999 for k in hot})
assert len(ordinary)==97 and combine(ordinary,'rank13-alternate-223-','ordinary')==11081234
high=defaultdict(list)
count=0;seen=set()
for ln in S('rank13-223-high-plan.txt').splitlines():
    k,w,i,j,l,r=ln.split()
    assert ln not in seen
    seen.add(ln)
    l,r=int(l),int(r)
    assert 8000000<=l<=r
    raw='rank13-223-high-'+'-'.join(ln.split())
    assert S(raw+'.done').strip()=='0'
    m=json.loads(S(raw+'.out'))
    assert (m['t'],m['begin'],m['end'],m['hits'])==('13/223/'+k.replace('-','/')+':refined:'+j,l,r,0)
    count+=m['pcount']
    high[k,w,i,j].append((l,r))
assert {tuple(map(int,k.split('-'))) for k,_,_,_ in high}==hot
for ls in high.values():contiguous(ls,min(a for a,_ in ls))
for k in hot:
    assert min(a for (a1,_,_,_),xs in high.items() for a,_ in xs if a1=='-'.join(map(str,k)))==8000000
assert len(seen)==225 and count==6475495
print('152 GMP + 97 ordinary + 225 high receipt scopes and counters; three seams match (not coverage of the generated high boxes)')

profile={}
for ln in Path(__file__).with_name('regenerated-223-profile.out').read_text().splitlines():
    if ln.startswith('DONE 223 '):continue
    a,c,e=map(int,ln.split())
    assert (a,c) not in profile
    profile[a,c]=e
finite={}
for a,b,c,d,e,f in gmp:
    if f:
        assert a==b and c==d
        finite[a,c]=max(finite.get((a,c),0),f)
assert len(profile)==9187 and len(finite)==9
assert all(profile[k]==end for k,end in finite.items())
print('9187 projected GMP endpoints regenerated, with all nine finite fourth-prime ceilings equal to the scope plans.')
