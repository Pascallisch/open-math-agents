"""Independent check of the Lemma UV enumeration on the REAL b=1 K=56 box (no shared enumeration code): over every u in a 2^21
sub-range and every k in [1,kmax] (κ<D so at most one v per u: v=(2Au-k)/D with k ≡ 2Au mod D), brute-force decides whether
(u mod m, v mod m) is admissible for all small moduli m (pure-Python admissibility: exists units x,y mod m with x+y≡u+1, xy≡v,
F(x,y)≡0). The set of such u must equal the set of u that uvsieve.enumeration visits (instrumented)."""
import sys, json, math
from math import gcd
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import box_one, cdiv
import uvsieve
A,s,D,_=core(1); mods=[3,4,5,7,11]
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
for a,c in [(2,3),(3,2)]:
    bx=[x for x in U[str([a,c])] if x['K']==56][0]; lo,hi=bx['q']
    _,lo,hi,Rlo,Rhi,k1,k2=box_one(A,s,D,a,c,6,56,lo,hi); kap=min(k1,k2); kmax=cdiv(kap.numerator,kap.denominator)-1
    assert kmax<D
    U0=lo+Rlo-1+123456789; U1=U0+(1<<21)-1
    adm={}
    def ok(m,uu,vv):
        key=(m,uu,vv)
        if key not in adm:
            S=lambda x,e: sum(pow(x,i,m) for i in range(e+1))%m
            adm[key]=any(gcd(x,m)==1 and gcd(y,m)==1 and (x+y)%m==(uu+1)%m and (x*y)%m==vv and
                         (2*A*pow(x,a,m)*pow(y,c,m)-s*S(x,a)*S(y,c)-6)%m==0 for x in range(m) for y in range(m))
        return adm[key]
    brute=set()
    for u in range(U0,U1+1):
        k=(2*A*u)%D
        if not (1<=k<=kmax): continue
        v=(2*A*u-k)//D
        if all(ok(m,u%m,v%m) for m in mods): brute.add(u)
    # instrumented run: capture enumerated u
    seen=set(); orig=uvsieve.enum_off
    Uc0,Vc0,M0=uvsieve.crt_pairs(A,s,6,a,c,mods[:-1]); mL=mods[-1]; codeL=uvsieve.Sm(A,s,6,a,c,mL); M=M0*mL; invL=pow(M0,-1,mL); m=D*M; al=(2*A*M)%m
    for cd in codeL.tolist():
        uL,vL=divmod(cd,mL)
        Uc=Uc0+M0*(((uL-Uc0%mL)*invL)%mL); Vc=Vc0+M0*(((vL-Vc0%mL)*invL)%mL)
        for c1,c2 in zip(Uc.tolist(),Vc.tolist()):
            be=(2*A*c1-D*c2-1)%m; I0=cdiv(U0-c1,M); I1=(U1-c1)//M
            if I1<I0: continue
            for i in uvsieve.enum_off(al,be,m,I0,I1,0,kmax-1): seen.add(c1+M*i)
    print((a,c),'brute admissible u:',len(brute),'| enumerated:',len(seen),'| equal:',brute==seen)
