"""Exact end-to-end control on genuine small odd P with 2P-sigma(P)=d.
Sigma_P computed exactly by bitset DP; sums over rows by exact interval arithmetic (no lemma used).
For pairs (a,b) and genuine primes q<r satisfying abundance, both deletions deficient, E>=g', and
the wide inequality 2r-q > P-d-(2g'-1), check whether [g',E] (hence E) is represented."""
import sys, random
from sympy import divisors, nextprime, divisor_sigma
def sums_bitset(ds):
    b=1
    for x in ds: b|=b<<x
    return b
def to_intervals(b):
    s=bin(b)[2:][::-1]; iv=[]; i=0; n=len(s)
    while i<n:
        if s[i]=='1':
            j=s.find('0',i)
            if j<0: j=n
            iv.append((i,j-1)); i=j
        else:
            j=s.find('1',i)
            if j<0: break
            i=j
    return iv
def merge(iv):
    iv.sort(); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]+1:
            if b>out[-1][1]: out[-1]=(out[-1][0],b)
        else: out.append((a,b))
    return out
def add_row(A,Sig,m,cap):
    out=list(A)
    for (s,e) in Sig:
        if m*s>cap: break
        for (a,b) in A:
            lo=a+m*s
            if lo>cap: break
            if m<=b-a+1: out.append((lo,min(b+m*e,cap)))
            elif e-s>4000:
                continue  # lower bound: skip disjoint point-expansion of a long block
            else:
                for t in range(s,e+1):
                    if a+m*t>cap: break
                    out.append((a+m*t,min(b+m*t,cap)))
    return merge(out)
def sig(p,e): return (p**(e+1)-1)//(p-1)
def run(P,pairs,tries=20000,seed=1,want=3):
    S=int(divisor_sigma(P)); d=2*P-S; T=2*P//d; assert 2*P%d==0
    ds=divisors(P); prop=ds[:-1]
    ball=sums_bitset(ds); bprop=sums_bitset(prop)
    Sig=to_intervals(ball); Sigp=to_intervals(bprop)
    g=None
    for gg in range(1,P//2):
        mask=((1<<(P-d-2*gg+1))-1)<<gg
        if bprop&mask==mask: g=gg;break
    gapmax=max(b2-e1 for (_,e1),(b2,_) in zip(Sig,Sig[1:]))
    print(f"P={P} d={d} T={T} S={S} tau={len(ds)} centre g'={g} Sigma_P intervals={len(Sig)} max gap={gapmax}",flush=True)
    rng=random.Random(seed); found={}
    for (a,b) in pairs:
        cnt=0
        for _ in range(tries):
            q=nextprime(T+1+rng.randrange(0,T))
            if q>=2*T or P%q==0: continue
            k=q-T
            rmax=(T*(q-1)-2)//k; rmin=max(q+2,(P-d-(2*g-1)+q)//2+1)
            if rmin>rmax: continue
            r=nextprime(rng.randrange(rmin-1,rmax))
            if r>rmax or P%r==0: continue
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
            cov=any(x<=g and y>=E for (x,y) in A)
            rep=any(x<=E<=y for (x,y) in A)
            found.setdefault((a,b),[]).append(dict(q=q,r=r,k=k,E=E,interval_g_to_E=cov,E_represented=rep)); cnt+=1
            if cnt>=want: break
        print((a,b),found.get((a,b),'no admissible (q,r) found in tries'),flush=True)
    return found
if __name__=='__main__':
    P=int(sys.argv[1])
    run(P,[(1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(3,2)])
