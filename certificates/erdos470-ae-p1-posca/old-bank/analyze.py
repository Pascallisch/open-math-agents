# Diagnostics + controls on the instance file: hole structure of the bank, a-distribution, h values.
import sys, json, collections, random, numpy as np
sys.path.insert(0,'.')
from bank import divisors, bank, bits  # noqa (bank.py guarded below)
inst=[json.loads(l) for l in open(sys.argv[1])]
ca=collections.Counter(i['a'] for i in inst); ch=collections.Counter(i['h'] for i in inst)
print('instances',len(inst),'a-dist',dict(sorted(ca.items())),'h-dist',dict(ch.most_common(8)))
print('distinct A',len({i['A'] for i in inst}), 'E range',min(i['E'] for i in inst),max(i['E'] for i in inst))
# hole structure
holes_hist=collections.Counter(); nontriv=[]
cache={}
for i in inst:
    A=i['A']
    if A not in cache:
        ds,_=divisors(A); T=sum(ds)-A; B=bits(bank(ds[:-1]),T)
        H=np.flatnonzero(B==0); cache[A]=(T,H)
    T,H=cache[A]
    holes_hist[len(H)]+=1
    # holes in E's residue class mod h, below u (where E lives)
    Hc=[int(x) for x in H if x%i['h']==i['E']%i['h'] and x<i['u']]
    if Hc: nontriv.append((A,i['r'],i['a'],i['h'],i['E'],len(H),Hc[:6]))
print('hole-count histogram (instances):',dict(sorted(holes_hist.items())[:15]),'... max',max(holes_hist))
print('instances with a bank hole in E residue class mod h below u:',len(nontriv))
for x in nontriv[:12]: print('  ',x)
