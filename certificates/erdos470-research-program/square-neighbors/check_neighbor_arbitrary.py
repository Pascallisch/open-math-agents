"""Check all signs, prime valuations and polynomial degeneracies independently."""
from math import comb, prod


def factor(n):
    out={}; p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1; n//=p
        p=3 if p==2 else p+2
    if n>1: out[n]=1
    return out


def sigma(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factor(n).items())


actual=blocks=nonfresh=0
for j in range(2,13):
    for x in range(2,501,2):
        n=x**j-1
        if n>10**8: break
        E=sigma(n)-2*n
        if E<=0:continue
        assert E%4==2
        actual+=1
        for eps in (-1,1) if j%2==0 else (-1,):
            z=x+eps
            for q,e in factor(z).items():
                s=factor(j).get(q,0); A=z//q**e; F=(q**(e+s+1)-1)//(q-1)
                R=2*(A-eps*q**(s+1))**j+(E-2)*q**(j*(s+1))
                assert F>1 and R and R%F==0 and R%q==2*pow(A,j,q)%q
                if j==2 and not (e==1 and eps==-1 and E==2 and A==1):
                    assert q**(3*e)<=(E+8)**3*z**2
                blocks+=1; nonfresh+=bool(s)
print('abundant n, neighboring blocks, nonfresh cases',actual,blocks,nonfresh)

cases=vanish=0
for j in range(2,12):
    for e in range(1,j+1):
        for eps in (-1,1) if j%2==0 else (-1,):
            for A in range(1,12,2):
                for E in range(2,100,4):
                    coefs=[2*comb(j,k)*A**(j-k)*(-eps)**k for k in range(j+1)]
                    coefs[-1]+=E-2
                    for top in range(j,e-1,-1):
                        leading=coefs[top]
                        for delta in range(e+1):coefs[top-delta]-=leading
                    zero=not any(coefs)
                    assert zero==(e==1 and eps==-1 and E==2-2*(-1)**j*(A-1)**j)
                    cases+=1;vanish+=zero
print('exact polynomial divisions, permitted zero remainders',cases,vanish)
