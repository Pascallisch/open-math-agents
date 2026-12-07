"""H-structured model: Sigma_P lower bound built only from the 22 H-coins and the inherited centre
(g=954): C ∪ [g,M] ∪ (P-d-C) ∪ (P+C) ∪ [P+g,S-g] ∪ (S-C); proper version: C ∪ [g,M] ∪ (P-d-C).
Exact interval-arithmetic sums over the rows of N=P q^a r^b (no lemma used); arithmetic skeleton
(T,q,r) satisfying J>=2 even, abundance, both deletions deficient, E>=g, wide 2r-q>P-d-1907."""
import sys, random
from sympy import nextprime, prevprime, isprime
from control import merge, add_row, sig
from coins import C, g
Cl=sorted(c for c in C if c<=g)
def iv_of_points(pts):
    return merge([(p,p) for p in pts])
def model(P,d):
    S=2*P-d; M=P-d-g
    full=iv_of_points(Cl)+[(g,M)]+iv_of_points([P-d-c for c in Cl])+iv_of_points([P+c for c in Cl])+[(P+g,S-g)]+iv_of_points([S-c for c in Cl])
    prop=iv_of_points(Cl)+[(g,M)]+iv_of_points([P-d-c for c in Cl])
    return merge(full),merge(prop)
def msig(m,q,r):
    x=1
    for p in (q,r):
        e=0
        while m%p==0: m//=p;e+=1
        x*=sig(p,e)
    return x
def test(d,T,a,b,rng,mode):
    P=d*T//2; S=2*P-d
    Sig,Sigp=model(P,d)
    u={6:(7,4),18:(5,4),30:(8,7)}[d]
    for _ in range(4000):
        q=nextprime(T+1+rng.randrange(0,T*(u[0]-u[1])//u[1]))
        k=q-T; rmax=(T*(q-1)-2)//k; rmin=max(q+2,(P-d-1907+q)//2+1)
        if rmin>rmax: continue
        r=prevprime(rmax+1) if mode=='top' else nextprime(rng.randrange(rmin-1,rmax))
        if r>rmax or r<rmin: continue
        m0=q**a*r**b; E=S*msig(m0,q,r)-2*P*m0
        if E<g or S*msig(m0//q,q,r)-2*P*(m0//q)>=0 or S*msig(m0//r,q,r)-2*P*(m0//r)>=0: continue
        mults=sorted(q**i*r**j for i in range(a+1) for j in range(b+1))
        A=[(x,min(y,E)) for (x,y) in Sig if x<=E]
        for m in mults[1:]:
            A=add_row(A,Sigp if m==m0 else Sig,m,E)
            A=[iv for iv in A if iv[1]-iv[0]>=2000 or iv[0]<=E<=iv[1]]  # prune: lower bound only
        hole=[(y1+1,x2-1) for (x1,y1),(x2,y2) in zip(A,A[1:]) if x2-1>=g]
        firsthole=next(((lo,hi) for lo,hi in hole if hi>=g),None)
        return dict(T=T,q=q,k=k,r=r,r_over_q=round(r/q,2),E=E,covered_g_to_E=any(x<=g and y>=E for x,y in A),
                    E_rep=any(x<=E<=y for x,y in A),n_holes_below_E=len([h for h in hole if h[0]<=E]),first_hole=firsthole)
    return None
if __name__=='__main__':
    rng=random.Random(7)
    ds=[int(x) for x in sys.argv[1:]] or [18,30,6]
    for d in ds:
        for T in ({18:[30011],30:[30011],6:[30011]}[d]):
            if (d*T)%2: continue
            for (a,b) in [(1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(3,2)]:
                for mode in ('rand','top'):
                    res=test(d,T,a,b,rng,mode)
                    print(d,(a,b),mode,res,flush=True)
