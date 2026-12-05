"""Residues of actual lower-half holes at all positive heights."""
from math import gcd, isqrt
H=906465; S=786975; F=92; Z={2,14,17,70,73,85,88,91}
def singleton(H,s,q,Z):
    d=s-q; a=H-q
    def digits(c):
        return [j for j,x in enumerate((c,q+c,2*q+c))
                if any(0<=u<=s and u not in Z and s-u not in Z for u in (x,x-H))]
    trial=set(Z)|{s-z for z in Z}|{a+d-z for z in Z}|{a+z for z in Z}
    K=[set(),set(),set()]
    for c in trial:
        if not 0<=c<q:continue
        J=digits(c)
        if len(J)==1:K[J[0]].add(c)
    U={u for z in Z for u in (z,s-z) if 0<=u<q}
    return U|{q+c for c in K[2]}, {q*j+c for j in range(3) for c in K[j]},K

def orbit(q,A,T,Z,g):
    state={z%g:z for z in Z}
    seen=set();rows=[];hit=None
    while tuple(sorted(state)) not in seen:
        seen.add(tuple(sorted(state)))
        nxt={a%g:a for a in sorted(A)}
        for _,x in sorted(state.items()):
            for t in sorted(T):
                a=q*x+t
                nxt.setdefault(a%g,a)
        h=len(rows)+1
        rows.append(len(nxt))
        if 0 in nxt and hit is None:hit=(h,nxt[0])
        state=nxt
    return rows,hit
if __name__=='__main__':
    for q in range(S-2*F+2,S+1):
        if any(q%d==0 for d in range(2,isqrt(q)+1)):continue
        A,T,K=singleton(H,S,q,Z)
        row105,hit105=orbit(q,A,T,Z,105)
        row210,hit210=orbit(q,A,T,Z,210)
        print(q,'fixed-low',not T, 'K',list(map(sorted,K)), '105',hit105, '210',hit210,'states',row105)
