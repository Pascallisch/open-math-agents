"""Direct finite-ring checks of profile-preserving full local lifts."""
from itertools import product
from random import Random

def v(n,p,cap=80):
    k=0
    while k<cap and n%p==0:k+=1;n//=p
    return k

def P(x,e):return (x**(e+1)-1)//(x-1) if x!=1 else e+1
def steps(p,e,x,f):
    if p==2:
        return f-v(e+1,p)+2 if e%2 and x%4==3 else 2
    return f-v(e+1,p)+1 if x%p!=1 and pow(x,e+1,p)==1 else 1

rng=Random(288)
tested=passed=border=nonunit=0
for p,M in [(2,5),(2,6),(2,7),(3,3),(3,4),(5,3),(7,2)]:
    mod=p**M
    u=4 if p==2 else p
    units=[x for x in range(1,mod) if x%p]
    for n in (1,2,2,2,3):
        for _ in range(38):
            es=rng.choices((1,2,3,4,5,6,7,8,9,12,13),k=n)
            xs=rng.choices(units,k=n)
            fs=[v(P(x,e),p) for x,e in zip(xs,es)]
            if max(fs)>=M:continue
            sv=rng.randrange(4);s=p**sv*rng.choice(units)
            tau=rng.choices((0,1,2),weights=(5,2,1))[0];t=p**tau*rng.choice(units)
            choices=[]
            for i,e in enumerate(es):
                lam=tau+v(e,p);al=sv+sum(fs)-fs[i]
                if al>lam:
                    m=steps(p,e,xs[i],fs[i])+lam
                    if m<=M:
                        eta=2**(m-1) if p==2 and fs[i]==0 and al==lam+1 else 0
                        choices.append((m,i,eta))
            if not choices:continue
            m,i,eta=min(choices)
            fun=[[(pow(y,e,mod),P(y,e)%mod) for y in units if y%u==x%u and v(P(y,e),p)==f]
                 for e,x,f in zip(es,xs,fs)]
            states={(1,1)}
            for coeffs in fun:
                states={(a*b%mod,c*d%mod) for a,c in states for b,d in coeffs}
            outputs={(t*r-s*k)%mod for r,k in states}
            possible={(t*r-eta)%p**m for r,_ in states}
            assert outputs=={r for r in range(mod) if r%p**m in possible}
            tested+=1
            passed+=len(outputs)
            border+=int(bool(eta));nonunit+=int(tau>0)
assert tested>750 and border>10 and nonunit>100
print(f'{tested} dominant valuation profiles, {passed} exact local output residues, {border} translated dyadic boundary cases, {nonunit} nonunit product coefficients')
