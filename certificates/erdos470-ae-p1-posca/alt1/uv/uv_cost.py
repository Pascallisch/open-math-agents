"""Cost model, Lemma UV per box (b=1): T(M) = ρ (t_c M + t_h W_u κ'/M), κ'=kmax/D; optimum M*=sqrt(t_h W κ'/t_c), T*=2ρ sqrt(t_c t_h W κ').
Measured: t_c=10.2us/class (bench_uv: 42.3M classes 430s), t_h≈3.6us/window-hit, ρ=|S_M|/M≈0.095 (moduli 3,4,5,7,11,13,17,19,23).
Compared with the numba q-sieve model (crt/recost.out, anchored on measured K=44)."""
import sys, json, math
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import box_one, cdiv
A,s,D,_=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
tc,th,rho=10.2e-6,3.6e-6,0.095
qs={}
for l in open('../crt/recost.out'):
    if l.startswith('| ('):
        p=[x.strip() for x in l.strip('|\n').split('|')]; qs[(p[0],int(p[1]))]=float(p[3])
print('| pair | K | log2 W_u | log2 kmax/D | UV core-h | q-sieve core-h | best |'); print('|---|---|---|---|---|---|---|')
tot={}
for pr in [(2,3),(3,2)]:
    for bx in U[str(list(pr))]:
        K=bx['K']
        if K<45: continue
        lo,hi=bx['q']; _,lo,hi,Rlo,Rhi,k1,k2=box_one(A,s,D,pr[0],pr[1],6,K,lo,hi); kap=min(k1,k2)
        kmax=cdiv(kap.numerator,kap.denominator)-1; W=(hi+Rhi)-(lo+Rlo)+1; kp=kmax/D
        T=2*rho*math.sqrt(tc*th*W*kp)/3600
        q=qs.get((str(pr),K)); best=min(T,q) if q else T
        tot[pr]=tot.get(pr,0)+best
        print('| %s | %d | %.1f | %.1f | %.3g | %s | %s |'%(pr,K,math.log2(W),math.log2(kp),T,'%.3g'%q if q else '-','UV' if (q is None or T<q) else 'q-sieve'))
print('TOTAL best-of-both core-h:',{str(k):round(v,1) for k,v in tot.items()})
