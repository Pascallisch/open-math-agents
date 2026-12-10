# Controls: (1) sigma sieve vs brute; (2) bitset bank vs independent set-DP on small A;
# (3) planted positive A=315 (E=74 in bank; known holes {2,307} flagged absent; planted fake E=2 -> miss);
# (4) margin diagnostic: E vs largest low hole.
import json, random, numpy as np, sys
from bank import divisors, bank, bits
random.seed(470)
def sig_brute(n): return sum(d for d in range(1,n+1) if n%d==0)
cands=[tuple(map(int,l.split())) for l in open('cands_1e7.txt')]
smp=random.sample(cands,40)
ok=all(sig_brute(c[3])==c[4] for c in smp if c[3]<2_000_000)
print('sigma(C) sample brute check:',ok)
ok2=True
for A in [315,735,1155,11115,15795,30345,40365]:
    ds,_=divisors(A); T=sum(ds)-A
    S={0}
    for d in ds[:-1]: S|={x+d for x in S}
    B=bits(bank(ds[:-1]),T)
    ok2 &= set(np.flatnonzero(B).tolist())==S
print('bitset bank == set-DP on 7 seeds:',ok2)
ds,_=divisors(315); T=sum(ds)-315; B=bits(bank(ds[:-1]),T)
print('315: T',T,'holes',np.flatnonzero(B==0).tolist(),'E=74 in bank',bool(B[74]),'planted E=2 flagged absent',not bool(B[2]))
inst=[json.loads(l) for l in open('inst_1e7.jsonl')]
cache={}; worst=None
for i in inst:
    A=i['A']
    if A not in cache:
        ds,_=divisors(A); T=sum(ds)-A; B=bits(bank(ds[:-1]),T); H=np.flatnonzero(B==0)
        cache[A]=max([int(x) for x in H if 2*x<T] or [0])
    m=i['E']-cache[A]
    if worst is None or m<worst[0]: worst=(m,A,i['r'],i['a'],i['h'],i['E'],cache[A])
print('min over instances of E - (largest low hole):',worst)
print('instances with E <= largest low hole:',sum(1 for i in inst if i['E']<=cache[i['A']]))
