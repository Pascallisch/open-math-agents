# Recompute exact H (greatest hole x, 0<=x<T/2) for stored POSCA-03 instances; compare with E and T-E.
# Holes are taken from the bitset packed into bytes (numpy), never by scanning [0,T/2) in Python.
import json, numpy as np, sys, collections
sys.path.insert(0,'.')
from bank import divisors, bank
def hole_list(b,T):
    by=np.frombuffer(b.to_bytes((T+8)//8+1,'little'),np.uint8)
    miss=np.unpackbits(~by & 0xFF,bitorder='little')
    idx=np.flatnonzero(miss)
    return idx[idx<=T].tolist()
inst=[json.loads(l) for l in open('inst.jsonl')]
cache={}
rows=[]
for i in inst:
    A=i['A']
    if A not in cache:
        ds,_=divisors(A); T=sum(ds)-A; holes=hole_list(bank(ds[:-1]),T)
        hs=set(holes); sym=all((T-x) in hs for x in holes)
        low=[x for x in holes if 2*x<T]
        H=max(low) if low else 0
        cache[A]=(T,holes,hs,low,H,sym)
    T,holes,hs,low,H,sym=cache[A]
    E=i['E']; h=i['h']
    inb=(0<=E<=T) and E not in hs
    cls=E%h
    lc=[x for x in low if x%h==cls]
    Hc=max(lc) if lc else 0
    # class holes anywhere in [0,T]
    call=[x for x in holes if x%h==cls]
    rows.append(dict(A=A,r=i['r'],a=i['a'],h=h,u=i['u'],D=i['D'],T=T,E=E,H=H,Hc=Hc,E_minus_H=E-H,
                     TmE_minus_H=(T-E)-H, Einbank=inb, EloT2=2*E<T, nholes=len(holes),
                     classholes=call, lowholes=low, sym=sym))
print('instances',len(rows),'distinct A',len(cache))
print('all banks symmetric (hole x <-> T-x):',all(v[5] for v in cache.values()))
print('E>H holds for all:',all(r['E']>r['H'] for r in rows),' min E-H:',min(r['E_minus_H'] for r in rows))
print('T-E>H holds for all:',all(r['TmE_minus_H']>0 for r in rows),' min (T-E)-H:',min(r['TmE_minus_H'] for r in rows))
print('E<=T for all:',all(r['E']<=r['T'] for r in rows),' max E/T:',max(r['E']/r['T'] for r in rows))
print('E<T/2 for all:',all(r['EloT2'] for r in rows))
print('E in bank all:',all(r['Einbank'] for r in rows))
print('instances with a hole in E class below T/2:',sum(1 for r in rows if r['Hc']>0))
print('E>Hc all:',all(r['E']>r['Hc'] for r in rows))
rows.sort(key=lambda r:r['E_minus_H'])
print('smallest margins E-H:')
for r in rows[:15]:
    print({k:r[k] for k in ['A','r','a','h','u','D','T','E','H','Hc','E_minus_H','TmE_minus_H']}, 'lowholes',r['lowholes'][:8])
rows2=sorted(rows,key=lambda r:r['TmE_minus_H'])
print('smallest upper margins (T-E)-H:')
for r in rows2[:8]:
    print({k:r[k] for k in ['A','r','a','h','u','D','T','E','H','E_minus_H','TmE_minus_H']})
json.dump(rows,open('diag_rows.json','w'))
