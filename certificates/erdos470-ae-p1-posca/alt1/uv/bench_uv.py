import sys, json, time, math
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import box_one, cdiv
from uvsieve import uv_scan
A,s,D,_=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
out=[]
for a,c in [(2,3),(3,2)]:
    for K in [56]:
        bx=[b for b in U[str([a,c])] if b['K']==K][0]; lo,hi=bx['q']
        b=box_one(A,s,D,a,c,6,K,lo,hi); _,lo,hi,Rlo,Rhi,k1,k2=b; kap=min(k1,k2)
        kmax=cdiv(kap.numerator,kap.denominator)-1
        U0=lo+Rlo-1; U1=hi+Rhi-1
        for mods in ([3,4,5,7,11,13,17],[3,4,5,7,11,13,17,19,23]):
            W=1<<40; st={}; t=time.time()
            h=uv_scan(A,s,D,a,c,6,U0,U0+W-1,kmax,mods,stats=st)
            dt=time.time()-t
            r=dict(pair=(a,c),K=K,log2Wu_full=round(math.log2(U1-U0+1),2),log2_kmax_over_D=round(math.log2(kmax/D),2),slice_log2=40,mods=mods,sec=round(dt,1),hits=h,**st)
            print(json.dumps(r),flush=True); out.append(r)
json.dump(out,open('bench_uv.json','w'))
