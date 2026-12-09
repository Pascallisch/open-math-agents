"""Apply boxk (d=6) to the Lemma-K open list of each b.  A pair is CLOSED if every dyadic q-box is
 (i) empty by the m-bound, or (ii) kap1 <= K0+1 (covered by the already-run role-1 HG cover on all of [p1,qmax], 0 candidates),
 and no box needs role 2 (role-2 boxes are reported separately)."""
import sys, json; sys.path.insert(0,'.')
from boxk import *; from kdiv import setup
from math import log2
K0s={1:1000}
res={}
for line in open('run_all.jsonl'):
    r=json.loads(line); b=r['b']; K0=K0s.get(b,100)
    A,s,D,p1,qmax,L=setup(b); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax))
    assert D*p1>2*A
    still=[]; role2={}; closed=[]
    for es,eb in r['pairs_left_small_prime_exp_es_big_eb']:
        st='closed'; worst=None; need2=[]
        for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
            bx=box_one(A,s,D,es,eb,6,K,lo,hi)
            if len(bx)<7:
                assert 'empty' in bx[1], bx; continue
            k1,k2=bx[5],bx[6]
            if k1<=K0+1: continue
            if k2<=K0+1: need2.append(bx[:5]); continue
            st='open'; break
        if st=='open': still.append([es,eb])
        elif need2: role2[str((es,eb))]=need2
        else: closed.append([es,eb])
    res[b]=dict(K0=K0,before=len(r['pairs_left_small_prime_exp_es_big_eb']),closed=len(closed),need_role2=len(role2),open=still,role2=role2)
    print(b,'before',res[b]['before'],'closed',len(closed),'role2',len(role2),'open',len(still),flush=True)
json.dump(res,open('run_box.json','w'))
