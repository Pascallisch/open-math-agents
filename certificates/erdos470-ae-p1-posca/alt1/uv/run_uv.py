import sys, json, time, math
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import box_one, cdiv
from uvsieve import uv_scan
b=int(sys.argv[1]); a,c=(int(x) for x in sys.argv[2].split(',')); Ks=[int(x) for x in sys.argv[3].split(',')]
mods=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [3,4,5,7,11,13,17,19,23]
A,s,D,_=core(b)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
for K in Ks:
    bx=[x for x in U[str([a,c])] if x['K']==K][0]; lo,hi=bx['q']
    bb=box_one(A,s,D,a,c,6,K,lo,hi); _,lo,hi,Rlo,Rhi,k1,k2=bb; kap=min(k1,k2)
    kmax=cdiv(kap.numerator,kap.denominator)-1
    U0=lo+Rlo-1; U1=hi+Rhi-1; st={}; t=time.time()
    h=uv_scan(A,s,D,a,c,6,U0,U1,kmax,mods,stats=st)
    print(json.dumps(dict(b=b,pair=[a,c],K=K,q=[lo,hi],R=[Rlo,Rhi],U=[U0,U1],kmax_log2=round(math.log2(kmax),2),mods=mods,hits=h,sec=round(time.time()-t,1),**st)),flush=True)
