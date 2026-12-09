import sys, json, time; sys.path.insert(0,'.')
from lemJ import *; from boxk import box_one, boxes_gen; from kdiv import setup
from math import gcd
b=1; A,s,D,p1,qmax,L=setup(b); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax)); K0=1000; g1=gcd(2*A,D)
DQ=int(sys.argv[1]) if len(sys.argv)>1 else 22; JQ=int(sys.argv[2]) if len(sys.argv)>2 else 14
def lg(x): return x.bit_length() if isinstance(x,int) else max(0,x.numerator.bit_length()-x.denominator.bit_length())
op=[x['pair'] for x in json.load(open('run_U_b1.json')) if x['status']!='closed']; out=[]
for es,eb in op:
    t0=time.time(); left=[]; hits=[]; how={}
    for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
        bx=box_one(A,s,D,es,eb,6,K,lo,hi)
        if len(bx)<7 or min(bx[5],bx[6])<=K0+1: continue
        _,lo2,hi2,Rlo,Rhi,k1,k2=bx; kap=min(k1,k2)
        ucnt=None if kap>=D else lg((hi2-lo2+1)+(Rhi-Rlo+1))+lg(kap)+2-lg(D)
        if ucnt is not None and ucnt<=22: continue          # already enumerated by Lemma U (run_U_b1, cap 22)
        J1=Jbound(A,s,D,es,eb,6,lo2,Rhi); J2=Jbound(A,s,D,eb,es,6,Rlo,hi2)
        if J1<1 or J2<1: how[K]='T'; continue
        costs={'direct':lg(hi2-lo2+1),'j':lg(J1),"j'":lg(J2)}
        m=min(costs,key=costs.get)
        if m=='direct' and costs[m]<=DQ: h,_=direct(A,s,D,es,eb,6,lo2,hi2)
        elif m=='j' and costs[m]<=JQ: h,_=jscan(A,s,D,es,eb,6,lo2,hi2,J1,1,es,eb)
        elif m=="j'" and costs[m]<=JQ: h,_=jscan(A,s,D,eb,es,6,Rlo,Rhi,J2,2,es,eb)
        else: left.append((K,m,costs[m],ucnt)); continue
        how[K]=m; hits+=h
    rec=dict(pair=[es,eb],status='HIT' if hits else ('closed' if not left else 'open'),hits=hits,how=how,left=left,sec=round(time.time()-t0,1))
    print(json.dumps(rec),flush=True); out.append(rec)
json.dump(out,open('run_J_b1.json','w'))
