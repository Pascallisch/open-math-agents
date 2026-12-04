# For odd abundant c<=6000 with G(c) and every BAD fresh prime p (rule false, p<=s-5),
# check N=c*p and N=c*p*r (r fresh prime, p<r<=p+400) are semiperfect: E(N) in Y(N).
# Y(cpr)=Y(cp)+r*Y(cp); Y(cp) computed exactly as a bitset.
from sympy import divisors, primerange, isprime, divisor_sigma as S
def Y(n):
    B=1
    for d in divisors(n): B|=B<<d
    return B
def inY(B,x): return x>=0 and (B>>x)&1
cs=[c for c in range(3,6001,2) if S(c)>2*c]
def G(c):
    ds=divisors(c)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    miss=((1<<(s+1))-1)&~B
    return miss==(1<<2)|(1<<(s-2))
cs=[c for c in cs if G(c)]
tot=bad=0
for c in cs:
    sg=int(S(c)); s=sg-c
    for p in list(primerange((sg-2)//2+1, s-4))+([ (sg-4)//2 ] if sg%2==0 and isprime((sg-4)//2) and (sg-4)//2<=s-5 else []):
        if c%p==0: continue
        if sg>=2*p+2 and sg!=2*p+4: continue
        pass
        bad+=1; n=c*p; Bn=Y(n); En=int(S(n))-2*n
        assert inY(Bn,En), (c,p)
        for r in primerange(p+1,p+400):
            N=n*r; E=int(S(N))-2*N; ok=False; sn=int(S(n)); z=max(0,-(-(E-sn)//r))
            while r*z<=E:
                if (Bn>>z)&1 and inY(Bn,E-r*z): ok=True;break
                z+=1
            tot+=1; assert ok,(c,p,r)
print("c with G(c):",cs); print("bad (c,p) pairs:",bad,"all c*p semiperfect; c*p*r tested:",tot,"all semiperfect")
