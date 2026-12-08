"""Audit of solve_R (Codex comment 213966655). Prints AUDIT lines; exits nonzero on failure."""
import sys, random, json
sys.path.insert(0,'../p27')
from fractions import Fraction as Fr
from gmpy2 import mpz, next_prime
import p28, p28_v1
from p28 import f_R, root_R
out={}
# 1. identity f = -(p-1)p^a [F - G sum p^-j - 6 p^-a]
random.seed(1)
for _ in range(3000):
    F=random.randint(1,10**6); G=random.randint(1,10**8); a=random.randint(1,30); p=random.randint(2,10**4)
    B=Fr(F)-G*sum(Fr(1,p**j) for j in range(1,a+1))-Fr(6,p**a)
    assert -(p-1)*p**a*B==f_R(F,G,a,p)
out['identity']='exact for 3000 random (F,G,a,p)'
# 2. counterexample to monotonicity
A,s,D,r,a=3,4,2,7,200; F=D*r-s; G=s*(r+1)
v=[f_R(F,G,a,mpz(p)) for p in (3,4,5)]
assert F==10 and G==32 and v[1]>v[0]>0>v[2]
out['monotone_counterexample']='confirmed: F=10,G=32,a=200: f(4)>f(3)>0>f(5); f not monotone, statement in v1 docstring false'
# 3. exhaustive small grid: brute roots vs root_R (v2) vs v1 inner bisection
def v1_roots(F,G,a):
    L=max(mpz(2),(3*G)//(4*F)); lo=max(mpz(2),1+(G-G//(L**a))//F-1); hi=G//F+2
    f=lambda p: f_R(F,G,a,p)
    if f(lo)>=0 and f(hi)<0:
        while hi-lo>1:
            m=(lo+hi)//2
            if f(m)>=0: lo=m
            else: hi=m
        return [int(lo)] if f(lo)==0 else []
    return []
nroots=0; v2miss=[]; v1miss=[]; v1miss_t1=[]
for F in range(1,41):
    for G in range(1,401):
        for a in range(1,9):
            br=[p for p in range(2,G+60) if f_R(F,G,a,p)==0]
            nroots+=len(br)
            if [int(x) for x in root_R(mpz(F),mpz(G),a)]!=br: v2miss.append((F,G,a,br))
            if a>=2:
                r1=v1_roots(mpz(F),mpz(G),a)
                if r1!=br:
                    v1miss.append((F,G,a,br))
                    if any(G-F*(p-1)>=1 for p in br): v1miss_t1.append((F,G,a,br))
out['grid']=dict(F='1..40',G='1..400',a='1..8',p_brute='2..G+59',roots=nroots,v2_mismatch=len(v2miss),
                 v1_mismatch=len(v1miss),v1_mismatch_with_t_ge_1=len(v1miss_t1),v1_examples=v1miss[:8])
assert not v2miss
# 4. physical sample: v1 and v2 agree and the v1 precondition f(lo)>=0>f(hi) holds for every a in its loop
from core1 import A_of
phys={}
for b in (1,4,40):
    A,s,D=A_of(b); r=next_prime(s//D); n=0; bad=0
    for _ in range(300):
        F=D*r-s; G=s*(r+1)
        h1,_=p28_v1.solve_R(A,s,D,r); h2,_,fam=p28.solve_R(A,s,D,r)
        assert h1==[] and h2==[] and fam is None
        L=max(mpz(2),(3*G)//(4*F)); a=2
        while L**a<G:
            lo=max(mpz(2),(G-G//(L**a))//F); hi=G//F+2
            if not (f_R(F,G,a,lo)>=0>f_R(F,G,a,hi)): bad+=1
            a+=1
        n+=1; r=next_prime(r)
    phys[b]=dict(r_tested=n,v1_precondition_failures=bad)
out['physical_sample']=phys
print(json.dumps(out,indent=1,default=str))
