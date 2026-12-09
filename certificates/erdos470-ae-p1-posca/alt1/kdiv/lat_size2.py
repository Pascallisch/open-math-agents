import sys, json; sys.path.insert(0,'.')
from boxk import *; from kdiv import setup
from math import gcd
b=int(sys.argv[1]) if len(sys.argv)>1 else 1
A,s,D,p1,qmax,L=setup(b); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax)); K0=1000 if b==1 else 100; g1=gcd(2*A,D)
print('b',b,'log2 g1',g1.bit_length()-1)
op=json.load(open('run_box.json'))[str(b)]['open']
def lg(x): return x.bit_length() if isinstance(x,int) else (x.numerator.bit_length()-x.denominator.bit_length())
tot={}
for es,eb in op:
    row=[]
    for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
        bx=box_one(A,s,D,es,eb,6,K,lo,hi)
        if len(bx)<7: continue
        _,lo,hi,Rlo,Rhi,k1,k2=bx; kap=min(k1,k2)
        if kap<=K0+1: continue
        row.append((K, lg((hi-lo+1)+(Rhi-Rlo+1))+lg(kap)+lg(g1)-1-lg(D)))
    mx=max(r[1] for r in row); tot[(es,eb)]=mx
    print((es,eb),'max log2 count %d'%mx,' '.join('%d:%d'%r for r in row if r[1]>-1))
print('pairs with max log2 count <= 20:',[p for p,v in tot.items() if v<=20])
