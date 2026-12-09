"""Cost estimate (not a proof) for Lemma V on the remaining boxes: in a q-sub-box of width w, R = ceil(ρ(q)) lies within ε+1 of the
line ρ0+ρ1 x (|ρ''| w^2/8 <= ε); with k ≡ 2A(q+R-1) mod D, 0<k<κ, this is a 3-D lattice with ≈ 2 w (ε+1) κ/D points per sub-box.
Total ≈ W_q/w + 2 W_q (ε+1) κ/D, minimised over ε. Requires κ < D."""
import sys, json; sys.path.insert(0,'.')
from boxk import box_one, boxes_gen; from kdiv import setup; from lemJ import rho
from math import log2, sqrt
A,s,D,p1,qmax,L=setup(1); A,s,D,p1,qmax=map(int,(A,s,D,p1,qmax))
op=[[2,2],[2,3],[2,4],[2,5],[3,2],[3,3],[3,4],[3,5],[4,2],[5,2],[6,2]]
left={tuple(r['pair']):[x[0] for x in r['left']] for r in map(json.loads,open('run_J_b1.out'))}
left[(3,5)]=[39,40,41,42,43,44,45]
for es,eb in op:
    row=[]; worst=0
    for K,lo,hi in boxes_gen(A,s,D,p1,qmax):
        if K not in left[(es,eb)]: continue
        bx=box_one(A,s,D,es,eb,6,K,lo,hi); _,lo2,hi2,Rlo,Rhi,k1,k2=bx; kap=float(min(k1,k2))
        if kap>=D: row.append('%d:κ>=D'%K); worst=999; continue
        h=max(1,(hi2-lo2)//1000); r0,r1,r2=(rho(s,D,lo2+i*h,es) for i in range(3)); rpp=abs(float((r0-2*r1+r2)))/h**2
        Wq=hi2-lo2+1; best=min((Wq/max(1,min(Wq,sqrt(8*e/max(rpp,1e-300))))+2*Wq*(e+1)*kap/D, e) for e in [2.0**i for i in range(0,120)])
        row.append('%d:%.0f'%(K,log2(best[0]))); worst=max(worst,log2(best[0]))
    print((es,eb),'worst log2 cost %.0f |'%worst,' '.join(row))
