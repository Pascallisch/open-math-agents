# Exact scan: odd N<=LIM, E=sigma(N)-2N in (0,C]; classify semiperfect/weird, rank, primitive; check family form d*p.
import sys
from common import *
LIM=int(sys.argv[1]); C=int(sys.argv[2])
sig,spf=sieve_sigma(LIM)
oddperfect=[]
rows=[]
from collections import defaultdict
stats=defaultdict(int)
fam_viol=[]
for N in range(3,LIM+1,2):
    E=sig[N]-2*N
    if E==0: oddperfect.append(N)
    if not (0<E<=C): continue
    pd=[d for d in divisors(N) if d<N]
    bits=subset_sums(pd,N)
    semi=(bits>>N)&1
    k=omega(N,spf)
    # primitive: no proper divisor abundant
    prim=all(sig[d]<=2*d for d in pd)
    stats[(k,'semi' if semi else 'weird','prim' if prim else 'nonprim')]+=1
    # family test: N = d*p, d odd perfect, p prime, gcd(p,d)=1
    isfam=False
    for d in pd:
        if sig[d]==2*d and N%d==0:
            p=N//d
            if spf[p]==p and d%p!=0:
                isfam=True
                if E!=2*d: fam_viol.append((N,'E!=2d'))
                if not semi: fam_viol.append((N,'not semi'))
    rows.append((N,E,k,semi,prim,isfam))
print('LIM',LIM,'C',C,'odd perfect found',oddperfect)
for key in sorted(stats): print(key,stats[key])
print('family violations',fam_viol)
# nonsemiperfect (weird) list
w=[r for r in rows if not r[3]]
print('odd abundant non-semiperfect (weird) count',len(w))
for r in w[:40]: print(' weird',r)
# non-family semiperfect
nf=[r for r in rows if r[3] and not r[5]]
print('semiperfect non-family count',len(nf), 'first', nf[:15])
# complement check: semi iff some subset of proper divisors sums to E
bad=0
for (N,E,k,semi,prim,isfam) in rows:
    pd=[d for d in divisors(N) if d<N]
    bE=(subset_sums(pd,E)>>E)&1
    if bool(bE)!=bool(semi): bad+=1
print('complement criterion mismatches',bad,'checked',len(rows))
