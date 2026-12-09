"""Per blocking box: Lemma T per box (j>=1 and j'>=1), J ranges, direct-q width."""
import sys, json; sys.path.insert(0,'.')
from boxk import *; from kdiv import setup
from alt1 import S,E
b=1; A,s,D,p1,qmax,L=setup(b); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax)); K0=1000
Lf=lambda q: D*q-2*A
def lg(x): return x.bit_length() if isinstance(x,int) else max(0,x.numerator.bit_length()-x.denominator.bit_length())
op=[x['pair'] for x in json.load(open('run_U_b1.json')) if x['status']!='closed']
res={}
for es,eb in op:
    row=[]
    for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
        bx=box_one(A,s,D,es,eb,6,K,lo,hi)
        if len(bx)<7 or min(bx[5],bx[6])<=K0+1: continue
        _,lo2,hi2,Rlo,Rhi,k1,k2=bx; kap=min(k1,k2)
        est=lg((hi2-lo2+1)+(Rhi-Rlo+1))+lg(kap)+2-lg(D)
        if not(kap>=D or est>22): continue
        J =(2*A*s*S(Rhi,eb-1)-6*Lf(lo2))//E(D,s,lo2,es)      # j <= J (role 1)
        J2=(2*A*s*S(hi2,es-1)-6*Lf(Rlo))//E(D,s,Rlo,eb)      # j' <= J2 (role 2)
        tag='T' if (J<1 or J2<1) else 'q%d/u%s/J%d/J\'%d'%(lg(hi2-lo2+1),'∞' if kap>=D else est,lg(J),lg(J2))
        row.append('%d:%s'%(K,tag))
    print((es,eb),' '.join(row))
