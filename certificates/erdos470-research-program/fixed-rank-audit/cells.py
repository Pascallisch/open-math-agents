# Implement Thing 1's stopping procedure (overflow-cell pruning) exactly with rationals, and test it.
# Coordinates: the k prime bases in increasing order p_1<...<p_k (ordering is a harmless refinement; cells violating order are dropped).
# Category per coordinate: ('esc',)  p>B, any exponent>=1
#                          ('fix',p,a) p<=B, exponent a<=B
#                          ('ovf',p) p<=B, exponent >B
import sys
from fractions import Fraction as Fr
from itertools import product
from common import sieve_sigma

def primes_upto(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(3,n+1) if s[i]]  # odd N: bases are odd primes
def Ipa(p,a): return Fr(p**(a+1)-1, p**a*(p-1))

def run(k,C,B, collect=False):
    assert B>C
    ps=primes_upto(B)
    cats=[('esc',)]+[('ovf',p) for p in ps]+[('fix',p,a) for p in ps for a in range(1,B+1)]
    stats=dict(total=0,overflow=0,drop_band=0,drop_Fabund=0,drop_Fperf=0,family=0,survive=0,fullyfixed=0)
    survivors=[]; families=[]
    band_hi=2+Fr(C,B)
    for cell in product(cats,repeat=k):
        stats['total']+=1
        # order consistency: fixed/ovf primes must be strictly increasing in their slots and <B<esc ; check pairwise
        fixedprimes=[c[1] for c in cell if c[0]!='esc']
        if len(set(fixedprimes))!=len(fixedprimes): continue
        # increasing order of bases
        vals=[(B+1 if c[0]=='esc' else c[1]) for c in cell]
        # escapes can be anywhere above B; compare non-escape slots positions: require non-escape primes increasing by slot and escapes after? simpler: only require distinctness; order not needed for correctness
        lo=Fr(1); hi=Fr(1); F=1; unresolved=[]
        for c in cell:
            if c[0]=='esc':
                lo*=1; hi*=1+Fr(1,B); unresolved.append(c)
            elif c[0]=='ovf':
                p=c[1]; lo*=Ipa(p,B+1); hi*=Fr(p,p-1); unresolved.append(c)
            else:
                p,a=c[1],c[2]; f=Ipa(p,a); lo*=f; hi*=f; F*=p**a
        if not unresolved:
            stats['fullyfixed']+=1; continue
        stats['overflow']+=1
        if hi<=2 or lo>band_hi:
            stats['drop_band']+=1; continue
        # sigma(F)
        from math import gcd
        def sigma(n):
            s=1; m=n; d=2
            while d*d<=m:
                if m%d==0:
                    e=0
                    while m%d==0: m//=d; e+=1
                    s*=(d**(e+1)-1)//(d-1)
                d+=1
            if m>1: s*=m+1
            return s
        sF=sigma(F)
        if sF>2*F:
            stats['drop_Fabund']+=1; continue
        if sF==2*F:
            # F perfect (includes F=1? sigma(1)=1<2 so no). family iff exactly one unresolved, esc, exponent one (exponent one part), 2F<=C, rank k-1
            if len(unresolved)==1 and unresolved[0][0]=='esc' and 2*F<=C:
                stats['family']+=1; families.append((F,cell)); continue
            stats['drop_Fperf']+=1; continue
        stats['survive']+=1
        survivors.append(cell)
    return stats,survivors,families

if __name__=='__main__':
    k=int(sys.argv[1]); C=int(sys.argv[2])
    for B in [int(x) for x in sys.argv[3:]]:
        st,surv,fam=run(k,C,B)
        print(f'k={k} C={C} B={B}',st,'families',[(f,c) for f,c in fam][:3])
        if surv and len(surv)<=60: print('   survivors',surv)
