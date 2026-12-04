# Escape hunt with an exact core certificate (Lemma H).
# Base c: deficient odd with G(c), s>=30. q: fresh prime with s(c)-5 < q <= s(c)+QW (the chain step fails).
# Lemma H: if P(m) contains [a, s-a] and r is a fresh prime with r <= s-2a+1 and m <= (s-2a)(r+1)+1,
# then P(mr) contains [a(r+1), s(mr)-a(r+1)].
# N = c*q*r1*...*rk (first powers, r in (q,q+W]) abundant. Certify semiperfect if E in the core of N,
# else test exactly by Lemma S when sigma(c_E) <= CAP, else count as unknown.
import sys
from fractions import Fraction as F
from sympy import divisors, primerange, factorint, divisor_sigma as S
CAP=3*10**8
ECAP=int(sys.argv[5]) if len(sys.argv)>5 else 4*10**7
def Pbits(n):
    ds=divisors(n)[:-1]; B=1
    for d in ds: B|=B<<d
    return sum(ds),B
def Ybits(n):
    B=1
    for d in divisors(n): B|=B<<d
    return B
def core(n):
    s,B=Pbits(n); miss=((1<<(s+1))-1)&~B; a=0
    while miss:
        h=(miss&-miss).bit_length()-1
        if h> s//2: break
        a=h+1; miss&=miss-1
    assert all((B>>x)&1 for x in range(a,s-a+1,max(1,(s-2*a)//1000)))
    assert ((((1<<(s-a+1))-1)>>a<<a) & ~B)==0
    return s,a,miss
bases=[int(x) for x in sys.argv[1].split(',')]; QW=int(sys.argv[2]); W=int(sys.argv[3]); DEPTH=int(sys.argv[4])
st={'exactT':0,'Emax_unknown':0,'abundant':0,'core':0,'exactS':0,'unknown':0,'weird':0,'Hfail':0}
ycache={}
for c in bases:
    sg=int(S(c)); s=sg-c
    for q in primerange(s-4, s+QW):
        if c%q==0: continue
        m0=c*q; s0,a0,_=core(m0); I0=F(int(S(m0)),m0)
        rs=[r for r in primerange(q+1,q+W) if c%r]
        def rec(i,m,sm,a,I,depth):
            if I>2:
                N=m; E=int(S(N))-2*N; st['abundant']+=1
                if a is not None and a<=E<=sm-a: st['core']+=1; return
                f=factorint(N); cE=1
                for p,e in f.items():
                    if p<=E: cE*=p**e
                if int(S(cE))<=CAP and cE<N:
                    if cE not in ycache: ycache[cE]=Ybits(cE)
                    ok=E<=int(S(cE)) and (ycache[cE]>>E)&1
                    st['exactS']+=1
                    if not ok: st['weird']+=1; print("WEIRD",N,f,"E",E,flush=True)
                elif E<=ECAP:
                    B=1; mask=(1<<(E+1))-1
                    for d in divisors(N):
                        if d>E: break
                        B|=(B<<d)&mask
                    st['exactT']+=1
                    if not (B>>E)&1: st['weird']+=1; print("WEIRD",N,f,"E",E,flush=True)
                else: st['unknown']+=1; st['Emax_unknown']=max(st['Emax_unknown'],E)
                return
            if depth==DEPTH: return
            for j in range(i,len(rs)):
                r=rs[j]
                if I*F(r+1,r)**(DEPTH-depth)<=2: break
                if a is not None and r<=sm-2*a+1 and m<=(sm-2*a)*(r+1)+1: a2=a*(r+1)
                else: a2=None; st['Hfail']+=1
                rec(j+1,m*r,int(S(m))+r*sm if False else (int(S(m))*(r+1)-m*r),a2,I*F(r+1,r),depth+1)
        rec(0,m0,s0,a0,I0,0)
    print("base",c,st,flush=True)
print("TOTAL",st)
