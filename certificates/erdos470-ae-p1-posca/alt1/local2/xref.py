"""Cross-reference of local2/scan.json closures with prior results.
N1-adm: b in p27b/m0.jsonl (65 N1-admissible b <= 130). Lemma G closes exactly the non-admissible b (check).
Within admissible b, classify each closed pair: 'N1v3' if v3(s)=1 and no unit classes (q,R) mod 3 make σ(q^a)σ(R^c) ≢ 0 mod 3
(N1's v3(σP)=1 condition), else 'M4' if a,c both even, else 'other' (with witness m)."""
import json, collections
from scan import core
d=json.load(open('scan.json'))
adm={json.loads(l)['b'] for l in open('/workspace/erdos470-grok-wt/certificates/erdos470-ae-p1-posca/p27b/m0.jsonl')}
J=json.load(open('../kdiv/open_after_J_b1_10.json')); U=json.load(open('../kdiv/open_after_U.json'))
S3=lambda q,e: sum(pow(q,i,3) for i in range(e+1))%3
tot=collections.Counter(); per={}
Gb=[]
for b in range(1,41):
    A,s,D,_=core(b); v3=0; t=s
    while t%3==0: t//=3; v3+=1
    inp=[tuple(x) for x in (J[str(b)] if str(b) in J else U[str(b)])]
    if b not in adm:
        Gb.append(b); tot['inadmissible_b_pairs']+=len(inp); continue
    c=collections.Counter()
    for k,(path,m) in d[str(b)]['obs'].items():
        a,cc=(int(x) for x in k.strip('()').split(','))
        if v3==1 and all(S3(q,a)*S3(R,cc)%3==0 for q in (1,2) for R in (1,2)): c['N1v3']+=1
        elif a%2==0 and cc%2==0: c['M4']+=1
        else: c['other_m%d'%m]+=1
    per[b]=dict(input=len(inp),v3s=v3,open=len(d[str(b)]['open']),**c)
    for kk,v in c.items(): tot['adm_'+kk.split('_')[0]]+=v
    tot['adm_input']+=len(inp); tot['adm_open']+=len(d[str(b)]['open'])
print('G-closed b:',Gb); print('N1-admissible b<=40:',sorted(x for x in adm if x<=40))
print('G == complement of N1-admissible (b<=40):', set(Gb)==set(range(1,41))-adm)
for b,v in per.items(): print(b,v)
print(dict(tot))
json.dump(dict(per=per,tot=tot,Gb=Gb),open('xref.json','w'))
