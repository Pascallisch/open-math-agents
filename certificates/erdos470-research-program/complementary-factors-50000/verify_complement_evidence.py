"""Verify explicit proper-divisor lists and the finite exponent splits without a search."""
from collections import Counter
from functools import lru_cache
from math import gcd,lcm,prod
from pathlib import Path
import json

@lru_cache(None)
def factor(n):
    entries=[];p=2
    while p*p<=n:
        e=0
        while n%p==0:
            e+=1;n//=p
        if e:entries.append((p,e))
        p=3 if p==2 else p+2
    if n>1:entries.append((n,1))
    return tuple(entries)
def sigma(n):return prod(sum(p**k for k in range(e+1)) for p,e in factor(n))
def val2(n):return (n&-n).bit_length()-1

root=Path(__file__).resolve().parent
raw=json.loads((root/'complement-evidence.json').read_text())
inputs={int(q) for q in raw}
assert inputs=={q for q in range(3,50001,2) if len(factor(q))>=3}
open_cases=set();counts=Counter()
for q in sorted(inputs):
    g=gcd(2*(q+1),sigma(q));a=2*(q+1)//g;b=sigma(q)//g
    def witness(core,terms):
        assert all(isinstance(v,int) and 0<v<core*q and core*q%v==0 for v in terms)
        assert len(set(terms))==len(terms) and sum(terms)==2*core
    def check(node,exact):
        candidate=b
        known_sigma=1
        for p,e in exact.items():
            candidate=lcm(candidate,p**e)
            known_sigma*=sum(p**j for j in range(e+1))
        candidate=lcm(candidate,b*known_sigma//gcd(a,known_sigma))
        if node.get('reason')=='denominator' or node.get('reason')=='incompatible required divisor':
            assert candidate%2==0 or gcd(candidate,q)>1
            return
        # Only one extra p is forced if the current minimal e has a local
        # divisor sum whose valuation exceeds the whole available v2(a).
        for p,e in factor(candidate):
            if val2(sum(p**j for j in range(e+1)))>val2(a):candidate*=p
        if node.get('reason')=='conflicting exponent':
            assert any(candidate%(p**(e+1))==0 for p,e in exact.items())
            return
        if 'open' in node:
            assert candidate%node['open']==0
            open_cases.add(q);return
        c=node['core']
        assert c>0 and candidate%c==0
        if node.get('reason')=='abundancy':
            assert sigma(c)*b>a*c;return
        if node.get('reason')=='subset':
            witness(c,node['terms']);return
        p=node['split'];lo=node['from'];hi=node['tail_exponent']
        assert factor(p)==((p,1),) and p not in exact
        assert lo>=1 and lo<hi and candidate%p**lo==0
        assert len(node['children'])==hi-lo
        for e,child in enumerate(node['children'],lo):check(child,exact|{p:e})
        tail=node['tail_core'];assert lcm(candidate,p**hi)%tail==0
        if node['tail']=='abundancy':assert sigma(tail)*b>a*tail
        else:witness(tail,node['tail'])
    check(raw[str(q)],{})
    counts[len(factor(q))]+=1
assert open_cases=={49791}
print('odd complements by number of prime bases',dict(sorted(counts.items())))
print('complete covered complements',len(inputs)-1,'sole unexcluded Q',sorted(open_cases))
assert factor(49791)==((3,1),(7,1),(2371,1)) and factor(389)==((389,1),)
assert gcd(2*(49791+1),sigma(49791))*778==2*(49791+1)
assert gcd(2*(49791+1),sigma(49791))*593==sigma(49791)
assert pow(593,388,389)==1 and all(pow(593,388//p,389)!=1 for p,_ in factor(388))
