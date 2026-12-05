from sympy import divisors, primerange
def ssum(ds):
    b=1
    for z in ds: b|=b<<z
    return b
def info(M):
    ds=divisors(M); A=ssum(ds[:-1]); s=sum(ds[:-1]); Y=A|(A<<M); sig=s+M
    holesA=[i for i in range(s+1) if not A>>i&1]; F=max(x for x in holesA if x<=s//2)+1
    return ds,A,s,Y,sig,holesA,F
def cls(x,M,s,sig,A,Y):
    if x<0: return "neg"
    if x>sig: return "over"
    if Y>>x&1: return "IN"
    if x<=s: return "holeA"
    if x<M: return "gap"
    return "M+hole"
for M in (105,765,735):
    ds,A,s,Y,sig,holesA,F=info(M); L=s-2*F+1
    print(f"M={M} s={s} F={F} L={L} holesA={holesA}")
    for p in primerange(L//2+1,min(M,L)+1):
        if M%p==0: continue
        n_ds=[d for d in ds]+[p*d for d in ds]; n_ds.sort()
        PA=ssum(n_ds[:-1]); K=sum(n_ds[:-1])
        cen=[n for n in range(F,K-F+1) if not PA>>n&1]
        if cen:
            n=cen[0]; t=n//p
            row={b:cls(n-b*p,M,s,sig,A,Y) for b in range(max(0,t-3),t+2)}
            print(f"  p={p} center holes {cen[:6]}{'...' if len(cen)>6 else ''} count={len(cen)}  n={n}: n-bp classes {row}")
        else:
            print(f"  p={p} ok")
