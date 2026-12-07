"""d=6 residual R6 countercontrol to the row method: (1,1), E inside the band (S+941q, 951q).
Model level (H-coin lower bound for Sigma_P) at T=30011 with exact interval sums, then an
arithmetic skeleton at the H scale T=H/3 (BPSW primes; skeleton only, no P is constructed)."""
from sympy import nextprime, isprime
from control import add_row, merge
from model import model
from coins import H, g
def find(T, kmax=40, verify=True):
    d=6; P=3*T; S=2*P-d
    out=[]
    q=T
    while True:
        q=nextprime(q)
        k=q-T
        if k>kmax: break
        A=(T-1)*(q+1)
        lo=S+941*q+1; hi=951*q-1
        for E in range(lo+(-lo)%6, hi, 6):
            num=A-E//6
            if num%(k+1): continue
            r=num//(k+1)
            if r<=951*q+g or not isprime(r): continue
            assert 6*(A-(k+1)*r)==E and E>=g
            assert 2*r-q > P-d-1907           # wide
            assert (T-1)*(r+1)-T*r<0 and (T-1)*(q+1)-T*q<0   # N/q=Pr, N/r=Pq deficient
            rec=dict(T=T,q=q,k=k,r=r,E=E,E_over_q=round(E/q,3))
            if verify:
                Sig,Sigp=model(P,d)
                Acur=[(x,min(y,E)) for x,y in Sig if x<=E]
                for m in sorted([q,r,q*r]):
                    Acur=add_row(Acur,Sigp if m==q*r else Sig,m,E)
                rec['E_represented_in_H_coin_model']=any(x<=E<=y for x,y in Acur)
            out.append(rec); break
        if len(out)>=3: break
    return out
if __name__=='__main__':
    for rec in find(30011): print('model',rec,flush=True)
    T=H//3
    for rec in find(T,kmax=10**6,verify=False)[:1]: print('H-scale skeleton',rec)
