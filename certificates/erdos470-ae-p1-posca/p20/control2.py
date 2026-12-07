"""Targeted control: for each pair, scan q prime in (T,2T) and even J (r=(T(q-1)-J)/k pinned near saturation)."""
import sys
from sympy import isprime, primerange
from control import *
def run2(P,pairs,want=2,Jcap=None):
    S=int(divisor_sigma(P)); d=2*P-S; T=2*P//d
    ds=divisors(P); prop=ds[:-1]
    ball=sums_bitset(ds); bprop=sums_bitset(prop)
    Sig=to_intervals(ball); Sigp=to_intervals(bprop)
    g=next(gg for gg in range(1,P//2) if bprop&(((1<<(P-d-2*gg+1))-1)<<gg)==(((1<<(P-d-2*gg+1))-1)<<gg))
    print(f"P={P} d={d} T={T} g'={g} maxgap={max(b2-e1 for (_,e1),(b2,_) in zip(Sig,Sig[1:]))}",flush=True)
    Jcap=Jcap or 4*T
    allres={}
    for (a,b) in pairs:
        res=[]
        for q in primerange(T+2,2*T):
            if P%q==0: continue
            k=q-T
            rmin=max(q+2,(P-d-(2*g-1)+q)//2+1)
            for J in range(2,Jcap,2):
                num=T*(q-1)-J
                if num%k: continue
                r=num//k
                if r<rmin: break
                if P%r==0 or not isprime(r): continue
                def msig(m):
                    x=1
                    for p in (q,r):
                        e=0
                        while m%p==0: m//=p;e+=1
                        x*=sig(p,e)
                    return x
                m0=q**a*r**b
                E=S*msig(m0)-2*P*m0
                if E<g or S*msig(m0//q)-2*P*(m0//q)>=0 or S*msig(m0//r)-2*P*(m0//r)>=0: continue
                mults=sorted(q**i*r**j for i in range(a+1) for j in range(b+1))
                A=[(x,min(y,E)) for (x,y) in Sig if x<=E]
                for m in mults[1:]:
                    A=add_row(A,Sigp if m==m0 else Sig,m,E)
                res.append(dict(q=q,k=k,J=J,r=r,E=E,interval_g_to_E=any(x<=g and y>=E for (x,y) in A),E_represented=any(x<=E<=y for (x,y) in A)))
                break
            if len(res)>=want: break
        print((a,b),res if res else 'none',flush=True); allres[(a,b)]=res
    return allres
if __name__=='__main__':
    run2(int(sys.argv[1]),[(1,2),(2,3),(3,1),(3,2),(1,1),(2,1),(2,2)])
