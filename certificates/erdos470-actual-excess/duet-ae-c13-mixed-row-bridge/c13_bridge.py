# AE-C13 scratch: (i) the CRT four-row form in both orientations, (ii) the two-row {1,t} bridge, (iii) intervals in U(R).
from sympy import factorint, divisors
def U(ds):
    s=1
    for d in ds: s|=s<<d
    return s
def has(bs,x): return x>=0 and (bs>>x)&1
def longest_interval(bs,top):
    best=(0,-1);cur=None
    for x in range(top+1):
        if has(bs,x):
            if cur is None: cur=x
            if x-cur>best[1]-best[0]: best=(cur,x)
        else: cur=None
    return best
controls=[(945,27,5),(1575,25,7),(146685,3,127),(9661275,81,367)]
for N,P,Q in controls:
    S=sum(divisors(N)); E=S-2*N; R=N//(P*Q); j=(E-2)//(2*R)
    p=min(factorint(P)); q=min(factorint(Q))
    A=U(divisors(R)); sR=sum(divisors(R))
    print(f"N={N} E={E} R={R} j={j} sigma(R)={sR} p={p} q={q}")
    for (u,v) in [(p,q),(q,p)]:
        # E = S(1+u+v) - c - u a + uv b ; residue c0 mod u, size need E >= v*S - (S stuff)
        A0=sR*(1+u+v); c0=(A0-E)%u
        n=0;first=None
        for b in range(sR+1):
            if not has(A,b): continue
            for a in range(sR+1):
                if not has(A,a): continue
                c=A0-E-u*a+u*v*b
                if 0<=c<=sR and has(A,c):
                    n+=1; first=first or (c,a,b)
        print(f"  CRT orientation u={u},v={v}: c0={c0}, need E>=v*S-ish: v*S={v*sR}, solutions={n}, first={first}")
    iv=longest_interval(A,sR)
    print(f"  longest interval in U(R): {iv} (length {iv[1]-iv[0]+1})")
    for t in divisors(P*Q):
        if t==1: continue
        ok=[b for b in range(sR+1) if has(A,b) and has(A,E-t*b)]
        if ok: print(f"  two-row {{1,{t}}}: E = a + {t}*b with b in {ok[:5]}{'...' if len(ok)>5 else ''}")
