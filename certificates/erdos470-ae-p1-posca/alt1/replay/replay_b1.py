"""INDEPENDENT replay of the ALT1 b=1 coverage (does not import boxk/lemU/lemJ/kdiv/alt1/hg2/PARI).
For every exponent pair (es,eb) of the 48-pair Lemma-K list at b=1 and every dyadic q-box, re-derive the box ranges and
certify the box by the first method that applies; print exactly what remains UNCOVERED.
Inputs taken as proved elsewhere (cited, not replayed here): smaller prime q in [p1,qmax] (p1=nextprime(floor(s/D)),
qmax=floor(2s/D)+2; ordering bound), Lemma T global table (pairs outside the 48), and the role-1 HG cover k<=1000
(replayed separately by kdiv/check_hg.py: 1000/1000 VALID([])).
Facts used per box (q in [lo,hi], R the larger prime):
 (F1) R = ceil(ρ(q)), ρ(q) = sσ(q^es)/E(q), E(q) = Dq^es - sσ(q^{es-1}); ρ decreasing, E increasing (q^a/σ(q^a) increasing).
 (F2) m-bound: σ(R^{eb-1}) <= E(q)-6.   (F3) Lemma K/S: 0<k<κ1, 0<k'<κ2.   (F4) Lemma U: k ≡ k' ≡ 2A(q+R-1) mod D, {q,R} roots of
      t^2-(u+1)t+(2Au-k)/D.  (F5) Lemma T/J: E_a(P) j = 2Asσ(Q^{c-1}) - 6L(P), j>=1 integer, both roles.
Methods: EMPTY | HG (κ1<=1001) | T (J<1) | U (2-D lattice rectangle enumeration, Gauss-reduced) | DIRECT (all primes q) |
         JSCAN (role 1 or 2) | UNCOVERED(costs)."""
import sys, json, time
from fractions import Fraction as Fr
from math import gcd, isqrt
import gmpy2
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
X0=88494327859513
def sg(p,e): return (p**(e+1)-1)//(p-1) if e>=0 else 0
A=1; s=1
for p,e in V: A*=p**e; s*=sg(p,e)
A*=X0; s*=sg(X0,1); D=2*A-s; M=2*A*s
p1=int(gmpy2.next_prime(s//D)); qmax=2*s//D+2
def Ef(P,a): return D*P**a-s*sg(P,a-1)
def Lf(P): return D*P-2*A
def cd(a,b): return -(-a//b)
def boxes():
    out=[]; K=-1
    while True:
        if K<0: lo,hi=p1,min(qmax,(2*A+D-1)//D)
        else:
            lo=max(p1,cd(2*A+(1<<K)*D,D)); hi=min(qmax,(2*A+(1<<(K+1))*D)//D)
            if cd(2*A+(1<<K)*D,D)>qmax: break
        if lo<=hi: out.append((K,lo,hi))
        K+=1
    # coverage check: contiguous from p1 to qmax
    assert out[0][1]==p1 and out[-1][2]==qmax and all(out[i][2]+1==out[i+1][1] for i in range(len(out)-1))
    return out
def ranges(es,eb,lo,hi):
    Eh=Ef(hi,es)
    if Eh<=6: return None
    Rlo=max(lo,cd(s*sg(hi,es),Eh)); El=Ef(lo,es)
    Rhi=cd(s*sg(lo,es),El) if El>6 else None
    a,b=2,(Rhi if Rhi else 1<<4000)
    if sg(2,eb-1)>Eh-6: return None
    while a<b:
        m=(a+b+1)//2
        if sg(m,eb-1)<=Eh-6: a=m
        else: b=m-1
    Rhi=a if Rhi is None else min(Rhi,a)
    return (Rlo,Rhi) if Rlo<=Rhi else None
def kappas(es,eb,lo,hi,Rlo,Rhi):
    k1=Fr(Lf(hi),sg(Rlo,eb-1))+Fr(M,Lf(lo)*lo**(es-1)); k2=Fr(Lf(Rhi),sg(lo,es-1))+Fr(M,Lf(Rlo)*Rlo**(eb-1)); return k1,k2
def isF(q,R,es,eb): return q<R and 2*A*q**es*R**eb-s*sg(q,es)*sg(R,eb)==6
def lat_enum(a,m,U0,U1,w1,w2):
    """all (u,w): U0<=u<=U1, w1<=w<=w2, w ≡ a u (mod m).  Lattice basis (1,a),(0,m); Gauss reduction in weighted norm;
       exact enumeration over integer coefficient x with exact y-interval."""
    Wu=U1-U0+1; Ww=w2-w1+1
    b1=[1,a%m]; b2=[0,m]
    nrm=lambda v: (v[0]*Ww)**2+(v[1]*Wu)**2
    dot=lambda v,w: v[0]*w[0]*Ww*Ww+v[1]*w[1]*Wu*Wu
    if nrm(b1)>nrm(b2): b1,b2=b2,b1
    while True:
        mu=round(Fr(dot(b1,b2),nrm(b1))); b2=[b2[0]-mu*b1[0],b2[1]-mu*b1[1]]
        if nrm(b2)>=nrm(b1): break
        b1,b2=b2,b1
    det=b1[0]*b2[1]-b1[1]*b2[0]; assert abs(det)==m
    # point = x b1 + y b2 ; x = (u*b2[1]-w*b2[0])/det  -> range of x over rectangle corners
    xs=[Fr(u*b2[1]-w*b2[0],det) for u in (U0,U1) for w in (w1,w2)]
    out=[]
    for x in range(cd(min(xs).numerator,min(xs).denominator), max(xs).numerator//max(xs).denominator+1):
        # u = x b1[0] + y b2[0] in [U0,U1];  w = x b1[1] + y b2[1] in [w1,w2]
        lo,hi=None,None
        for c,lo_,hi_ in ((b2[0],U0-x*b1[0],U1-x*b1[0]),(b2[1],w1-x*b1[1],w2-x*b1[1])):
            if c==0:
                if not (lo_<=0<=hi_): lo,hi=1,0
                continue
            l,h=(cd(lo_,c),hi_//c) if c>0 else (cd(hi_,c) if False else cd(-hi_,-c),(-lo_)//(-c))
            lo=l if lo is None else max(lo,l); hi=h if hi is None else min(hi,h)
        if lo is None: lo,hi=0,0
        for y in range(lo,hi+1):
            u=x*b1[0]+y*b2[0]; w=x*b1[1]+y*b2[1]
            if U0<=u<=U1 and w1<=w<=w2: out.append((u,w))
    return out
def U_box(es,eb,lo,hi,Rlo,Rhi,kmax):
    hits=[]; pts=lat_enum(2*A%D,D,lo+Rlo-1,hi+Rhi-1,1,kmax)
    for u,k in pts:
        N=2*A*u-k
        if N%D: continue
        disc=(u+1)**2-4*(N//D)
        if disc<0: continue
        r=isqrt(disc)
        if r*r!=disc or (u+1-r)%2: continue
        t=(u+1-r)//2
        for q,R in ((t,u+1-t),(u+1-t,t)):
            if lo<=q<=hi and Rlo<=R<=Rhi and isF(q,R,es,eb): hits.append((q,R))
    return hits,len(pts)
def Jb(a,c,Plo,Qhi): return (M*sg(Qhi,c-1)-6*Lf(Plo))//Ef(Plo,a)
def jscan(a,c,Plo,Phi,J,role,es,eb,cap):
    hits=[]; n=0; ivs=[]; tot=0
    for j in range(1,J+1):
        def ge(P,sh):
            e=Ef(P,a); T=s*sg(P,a)+sh*e
            return (j*e+6*Lf(P))*e**(c-1) >= M*sum(T**i*e**(c-1-i) for i in range(c))
        def first(sh):
            l,h=Plo,Phi+1
            while l<h:
                m=(l+h)//2
                if ge(m,sh): h=m
                else: l=m+1
            return l
        a0,b0=first(0),first(1)
        if b0>a0: ivs.append((a0,b0)); tot+=b0-a0
        if tot>cap: return None,tot
    for a0,b0 in ivs:
        for P in range(a0,b0):
            n+=1; e=Ef(P,a); Q=cd(s*sg(P,a),e)
            q,R=(P,Q) if role==1 else (Q,P)
            if isF(q,R,es,eb): hits.append((q,R))
    return hits,n
def direct(es,eb,lo,hi):
    hits=[]; n=0; q=int(gmpy2.next_prime(lo-1))
    while q<=hi:
        n+=1; e=Ef(q,es)
        if e>0:
            R=cd(s*sg(q,es),e)
            if isF(q,R,es,eb): hits.append((q,R))
        q=int(gmpy2.next_prime(q))
    return hits,n
def lg(x): return x.bit_length() if isinstance(x,int) else max(0,x.numerator.bit_length()-x.denominator.bit_length())
if __name__=='__main__':
    UC=int(sys.argv[1]); DC=int(sys.argv[2]); JC=int(sys.argv[3]); pairs=json.loads(sys.argv[4])
    for es,eb in pairs:
        t0=time.time(); how={}; unc=[]; hits=[]
        for K,lo,hi in boxes():
            rg=ranges(es,eb,lo,hi)
            if rg is None: how[K]='EMPTY'; continue
            Rlo,Rhi=rg; k1,k2=kappas(es,eb,lo,hi,Rlo,Rhi)
            if k1<=1001: how[K]='HG'; continue
            J1=Jb(es,eb,lo,Rhi); J2=Jb(eb,es,Rlo,hi)
            if J1<1 or J2<1: how[K]='T'; continue
            kap=min(k1,k2); kmax=cd(kap.numerator,kap.denominator)-1
            ucost=lg((hi-lo+1)+(Rhi-Rlo+1))+lg(kap)+2-lg(D) if kmax<D else 999
            c={'U':ucost,'DIRECT':lg(hi-lo+1)-5,'J1':lg(J1),'J2':lg(J2)}
            caps={'U':UC,'DIRECT':DC,'J1':JC,'J2':JC}; h=None; m=None; notes=[]
            for mm in sorted(c,key=c.get):
                if c[mm]>caps[mm]: continue
                if mm=='U': h,n=U_box(es,eb,lo,hi,Rlo,Rhi,kmax)
                elif mm=='DIRECT': h,n=direct(es,eb,lo,hi)
                elif mm=='J1': h,n=jscan(es,eb,lo,hi,J1,1,es,eb,1<<(JC+4))
                else: h,n=jscan(eb,es,Rlo,Rhi,J2,2,es,eb,1<<(JC+4))
                if h is not None: m=mm; break
                notes.append('%s intervals>2^%d'%(mm,JC+4))
            if h is None: unc.append(dict(K=K,q=[lo,hi],R=[Rlo,Rhi],log2_cost=c,notes=notes)); continue
            how[K]=m; hits+=h
        print(json.dumps(dict(pair=[es,eb],status='HIT' if hits else ('COVERED' if not unc else 'UNCOVERED'),hits=hits,how=how,uncovered=unc,sec=round(time.time()-t0,1))),flush=True)
