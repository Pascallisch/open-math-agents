"""Independent reconstruction of 229 plan envelopes, boxes, and result accounting."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,re

here=Path(__file__).resolve().parent
alt=here/'alt-data'; primary=here/'primary-data'
@cache
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
@cache
def rep(p,a):return (p**(a+1)-1)//(p-1)
def grid(path):return [tuple(map(int,s.split())) for s in path.read_text().splitlines()]
def tiles(blocks,start,end):
    t=sorted(blocks);assert t[0][0]==start and t[-1][1]==end
    assert all(a<=b or b==0 for a,b in t) and all(b+1==c for (_,b),(c,_) in zip(t,t[1:]))
def maximum(lo,test):
    if not test(lo):return lo-1
    hi=lo*2
    while test(hi):hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if test(mid):lo=mid
        else:hi=mid
    return lo


@cache
def exact_ceiling(bases):
    forbidden=prod(bases)*5*7*13
    def go(E,free,cursor):
        a=E[0]
        if 0 not in free and gcd(208*13**a-16,prod(bases))!=1:return F(0)
        for i,p in enumerate(bases,1):
            if i not in free and gcd(rep(p,E[i]),forbidden//p)!=1:return F(0)
        lower=F(208*13**a-16,105*13**a)*prod(F(rep(p,E[i]),p**E[i]) for i,p in enumerate(bases,1))
        if lower>=2:return F(0)
        upper=(F(208,105) if 0 in free else F(208*13**a-16,105*13**a))*prod(F(p,p-1) if i in free else F(rep(p,E[i]),p**E[i]) for i,p in enumerate(bases,1))
        if upper<2:return upper
        i=min(free,key=lambda i:(i-cursor)%len(E));nexti=(i+1)%len(E)
        E1=tuple(v+(1 if i else 2)*(j==i) for j,v in enumerate(E))
        return max(go(E,free-{i},nexti),go(E1,free,nexti))
    return go((2,)+(1,)*len(bases),set(range(len(bases)+1)),0)

R=exact_ceiling((229,257,773))
endpoint=maximum(775,lambda q:R*F(q,q-1)**2>=2-F(6,17745*q**2))
assert grid(primary/'rank13-229-profile.out')==[(257,773,endpoint)]
outer=[(230,251),(258,312),(313,317),(318,370),(371,0)]
tiles(outer+[(252,257)],230,0);assert not any(map(prime,range(252,257))) and prime(257)
pfx='rank13-gmp-229-'
parts=defaultdict(list);names=[]
for a,b,c,d in grid(primary/'rank13-gmp-229-257-resume-plan.txt'):
    parts[a,b].append((c,d));names.append(f'{pfx}257-s-{a}-{b}-{c}-{d}')
assert parts[258,772]==parts[774,0]==[(0,0)]
assert set(parts)=={(258,772),(773,773),(774,0)}
tiles(parts[773,773],775,endpoint)
names.extend(f'{pfx}p2-{a}-{b}' for a,b in outer)
def filed(where,name):
    p=where/name
    assert p.with_suffix('.done').read_text().strip()=='0'
    return p.with_suffix('.out').read_text().splitlines()
support=0
for name in names:
    lines=filed(primary,name);assert len(lines)==1
    m=re.fullmatch(r'DONE 229 supports=(\d+) core_boxes=(\d+) solve_boxes=(\d+) ceiling_boxes=(\d+) hits=0',lines[0]);assert m
    support+=int(m[1])
assert len(names)==len(set(names))==40 and support==36395897
print('Primary: exact independent refined endpoint',endpoint,'clean windows',len(names),'supports',support)


def low_receipt(name,expected2=None,expected3=None,range3=None):
    head,r=map(json.loads,filed(alt,name));assert head['p']==229 and not head['found'] and r['goal']==5 and not r['found']
    if expected2 is not None:
        reports=[json.loads(s) for s in (alt/name).with_suffix('.err').read_text().splitlines()]
        assert [h['p2'] for h in reports if 'p2' in h]==[expected2]
        if expected3 is not None:assert [h['p3'] for h in reports if 'p3' in h]==[expected3]
        if range3 is not None:assert all(range3[0]<=h['p3']<=range3[1] and not h['found'] for h in reports if 'p3' in h)
    return r['coreSupports']


fourth=defaultdict(list);fourth_total=0
for p,l,h in grid(alt/'rank13-check-229-low-fourth-plan.txt'):
    fourth[p].append((l,h));fourth_total+=low_receipt(f'rank13-check-229-low-fourth-{p}-{l}-{h}',241,p)
assert set(fourth)=={p for p in range(963,993) if prime(p)}
for p,rows in fourth.items():
    C=F(208*229*241*p,105*228*240*(p-1))
    stop=maximum(p+2,lambda q:C*F(q,q-1)**2>=2-F(6,17745*q*q))
    tiles(rows,p+2,stop)
special={(236,241),(344,349)}
fallback={(a,b) for a,b in special if not (alt/f'rank13-check-229-low-{a}-{b}.done').exists()}
third=defaultdict(list);third_total=defaultdict(int)
for p,l,h in grid(alt/'rank13-check-229-low-third-plan.txt'):
    if not any(a<=p<=b for a,b in fallback):continue
    third[p].append((l,h))
    if (p,l,h)==(241,963,992):third_total[p]+=fourth_total
    else:third_total[p]+=low_receipt(f'rank13-check-229-low-third-{p}-{l}-{h}',p,range3=(l,h))
assert set(third)=={p for a,b in fallback for p in range(a,b+1) if prime(p)}
for p,rows in third.items():
    C=F(208*229*p,105*228*(p-1))
    stop=maximum(p+2,lambda q:C*F(q,q-1)**3>=2-F(6,17745*q**3))
    tiles(rows,p+2,stop)
low=grid(alt/'rank13-check-229-low-plan.txt');tiles(low,230,0)
assert special<=set(low)
low_total=sum(sum(z for p,z in third_total.items() if a<=p<=b) if (a,b) in fallback else low_receipt(f'rank13-check-229-low-{a}-{b}') for a,b in low)
assert (len(low),low_total)==(62,8942549)


def high_outline(p2,p3,reverse):
    primes=(13,229,p2,p3);fixed=(5,7)+primes
    stride=tuple(2 if p==13 or any(q!=p and (p+1)%q==0 for q in fixed) else 1 for p in primes)
    good=[];Q=[((2,)+stride[1:],tuple(range(3,-1,-1) if reverse else range(4)))];visited=0
    while Q:
        a,free=Q.pop();visited+=1
        if any(any(q!=p and rep(p,a[i])%q==0 for q in fixed) for i,p in enumerate(primes) if i not in free):continue
        low=F(192,105)*prod(F(rep(p,e),p**e) for p,e in zip(primes,a))
        if low>=2:continue
        high=F(192,105)*prod(F(p,p-1) if i in free else F(rep(p,e),p**e) for i,(p,e) in enumerate(zip(primes,a)))
        T=105*prod(p**e for p,e in zip(primes,a)) if reverse else 17745
        z=8000000
        if high*F(z,z-1)**2<2-F(6,T*z*z):continue
        if high<2:
            lo=max(z,int(2/(2-low)));hi=maximum(lo,lambda t:high*F(t,t-1)**2>=2-F(6,17745*t*t))
            if lo<=hi:good.append(dict(P=list(primes),A=list(a),steps=list(stride),free=list(free),lo=lo,hi=hi))
        else:
            i=free[0];rest=free[1:]
            bumped=tuple(v+stride[i]*(i==j) for j,v in enumerate(a))
            Q.extend([(bumped,rest+(i,)),(a,rest)])
    return [visited,good]

targets={(257,773):'base',(293,449):'reverse',(313,499):'base',(373,397):'base'}
source=(alt/'rank13-upper-census-fourth.cjs').read_text()
line=next(s for s in source.splitlines() if 'hot=newSet' in s.replace(' ',''))
assert set(re.findall(r"(\d+/\d+)",line))=={f'{p}/{q}' for p,q in targets}
assert 'p>=8000000&&skipHot&&P[1]===229&&hot.has' in source
windows={}
for pair,way in targets.items():
    tag='-'.join(map(str,pair));transport=json.loads((alt/f'rank13-229-high-{tag}-boxes.json').read_text())
    for w in ('base','reverse'):
        assert high_outline(*pair,w=='reverse')==transport[w]
    windows.update({(tag,way,i):(d['lo'],d['hi']) for i,d in enumerate(transport[way][1])})

plan=defaultdict(list);visits=0;num=0;seen=set()
for row in (alt/'rank13-check-229-high-split-plan.txt').read_text().splitlines():
    tag,way,i,a,b=row.split();i,a,b=map(int,(i,a,b));k=(tag,way,i);num+=1
    s=tuple((k,a,b));assert s not in seen;seen.add(s)
    plan[k].append((a,b))
    r=json.loads(filed(alt,'rank13-check-229-high-'+'-'.join(row.split()))[-1]);assert (r['begin'],r['end'],r['hits'])==(a,b,0)
    visits+=r['pcount']

key=('257-773','base',0)
cut=max(b for _,b in plan[key])+1
for k,(a,b) in windows.items():tiles(plan[k],a,cut-1 if k==key else b)
refined=json.loads((alt/'rank13-229-high-257-773-base0-refined.json').read_text())['refined'][1]
initial=high_outline(257,773,False)[1][0]

def tighten(a,free,lo,hi):
    P=initial['P']
    for i,(p,e) in enumerate(zip(P,a)):
        if i not in free and any(q!=p and rep(p,e)%q==0 for q in [5,7]+P):return None
    A=F(192,105)*prod(F(rep(p,e),p**e) for p,e in zip(P,a));
    if A>=2:return None
    B=F(192,105)*prod(F(p,p-1) if i in free else F(rep(p,e),p**e) for i,(p,e) in enumerate(zip(P,a)))
    lo=max(lo,int(F(2)/(2-A)))
    if lo>hi:return None
    T=105*prod(p**e for p,e in zip(P,a))
    may=lambda q:B*F(q,q-1)**2>=2-F(6,T*q*q)
    if not may(lo):return None
    if not may(hi):hi=maximum(lo,may)
    return dict(P=P,A=a,steps=initial['steps'],free=free,lo=lo,hi=hi)

def width(z):return z['hi']-z['lo']+1
def split(z,depth):
    if depth==20 or not z['free']:return [z]
    candidates=[]
    for j in z['free']:
        e=z['A'][:];e[j]+=z['steps'][j]
        legs=[tighten(z['A'],[i for i in z['free'] if i!=j],z['lo'],z['hi']),tighten(e,z['free'],z['lo'],z['hi'])]
        candidates.append([r for r in legs if r is not None])
    if any(not group for group in candidates):return []
    for group in candidates:
        if len(group)==1:return split(group[0],depth+1)
    optimum=min(candidates,key=lambda g:sum(map(width,g)))
    if 10*sum(map(width,optimum))>12*width(z):return [z]
    return [end for c in optimum for end in split(c,depth+1)]

assert split(tighten(initial['A'],initial['free'],initial['lo'],initial['hi']),0)==refined
need=set(windows)
for i,v in enumerate(refined):
    a=max(cut,v['lo']);b=v['hi']
    if a<=b:
        k=('257-773','refined',i);need.add(k);tiles(plan[k],a,b)
assert set(plan)==need
assert (num,visits)==(188,35349634)
print('Alternate: 62 ordinary windows',low_total,'supports; 188 high windows',visits,'prime visits; all eight base/reverse envelopes and the refined continuation regenerated')
assert sum(map(prime,range(101,228)))==24
