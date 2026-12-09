"""Lemma U on all boxes of the still-open pairs at b (κ>K0+1 boxes); boxes with expected count > 2^CAP skipped (pair stays open)."""
import sys, json, time; sys.path.insert(0,'.')
from lemU import *; from kdiv import setup
from math import gcd
b=int(sys.argv[1]); CAP=int(sys.argv[2]); K0=1000 if b==1 else 100
A,s,D,p1,qmax,L=setup(b); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax)); g1=gcd(2*A,D)
op=json.load(open('run_box.json'))[str(b)]['open']; out=[]
for es,eb in op:
    t0=time.time(); st='closed'; nu=0; hits=[]; skipped=[]
    for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
        bx=box_one(A,s,D,es,eb,6,K,lo,hi)
        if len(bx)<7 or min(bx[5],bx[6])<=K0+1: continue
        _,lo2,hi2,Rlo,Rhi,k1,k2=bx; kap=min(k1,k2)
        est=((hi2-lo2+1)+(Rhi-Rlo+1))*kap*g1/D
        if kap>=D or est>2**CAP: st='open'; skipped.append(K); continue
        r=solve_box(A,s,D,es,eb,6,K,lo,hi); nu+=r['n']; hits+=r['hits']
    if hits: st='HIT'
    rec=dict(b=b,pair=[es,eb],status=st,u_enumerated=nu,hits=hits,skipped_boxes=skipped,sec=round(time.time()-t0,1))
    print(json.dumps(rec),flush=True); out.append(rec)
json.dump(out,open('run_U_b%d.json'%b,'w'))
