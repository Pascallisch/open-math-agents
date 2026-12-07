from control import *
import sys
from sympy import isprime
# (1,2) and (1,1) controls by r-scan below saturation
def scan(P,a,b,want=2,qmax_tries=200):
    S=int(divisor_sigma(P)); d=2*P-S; T=2*P//d
    ds=divisors(P); Sig=to_intervals(sums_bitset(ds)); Sigp=to_intervals(sums_bitset(ds[:-1]))
    bprop=sums_bitset(ds[:-1])
    g=next(gg for gg in range(1,P//2) if bprop&(((1<<(P-d-2*gg+1))-1)<<gg)==(((1<<(P-d-2*gg+1))-1)<<gg))
    out=[]
    for q in primerange(T+2,2*T):
        if P%q==0: continue
        k=q-T; rmax=(T*(q-1)-2)//k; rmin=max(q+2,(P-d-(2*g-1)+q)//2+1)
        r=rmax+1; n=0
        while n<3000:
            r=prevprime(r)
            if r<rmin: break
            n+=1
            if P%r==0: continue
            def msig(m):
                x=1
                for p in (q,r):
                    e=0
                    while m%p==0: m//=p;e+=1
                    x*=sig(p,e)
                return x
            m0=q**a*r**b; E=S*msig(m0)-2*P*m0
            if E<g or S*msig(m0//q)-2*P*(m0//q)>=0 or S*msig(m0//r)-2*P*(m0//r)>=0: continue
            mults=sorted(q**i*r**j for i in range(a+1) for j in range(b+1))
            A=[(x,min(y,E)) for (x,y) in Sig if x<=E]
            for m in mults[1:]: A=add_row(A,Sigp if m==m0 else Sig,m,E)
            out.append(dict(q=q,k=k,r=r,E=E,interval_g_to_E=any(x<=g and y>=E for (x,y) in A),E_represented=any(x<=E<=y for (x,y) in A)))
            break
        if len(out)>=want: break
    print(P,(a,b),out,flush=True)
from sympy import primerange, prevprime
for P in (33705,34335,449295):
    scan(P,1,2); scan(P,1,1)
