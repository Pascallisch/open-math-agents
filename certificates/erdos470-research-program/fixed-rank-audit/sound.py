# Soundness check of the pruning: for odd abundant N<=LIM with E<=C and B>C, if N lies in an overflow cell
# (some base >B or some exponent >B), the cell must not be dropped, unless N is in an explicit family d*p
# (d perfect, p prime, gcd(p,d)=1), which the rule recognises instead.
import sys
from fractions import Fraction as Fr
from common import *
from cells import Ipa
LIM=int(sys.argv[1])
sig,spf=sieve_sigma(LIM)
def factor(n):
    f=[]
    while n>1:
        p=spf[n]; a=0
        while n%p==0: n//=p; a+=1
        f.append((p,a))
    return f
ab=[N for N in range(3,LIM+1,2) if sig[N]>2*N]
print('odd abundant N<=',LIM,':',len(ab))
tot=0; ov=0; rec=0; bad=[]; kept=0; byrule={}
for C in [3,10,40,200,2000,20000,200000]:
  for B in [C+1,C+2,C+7,2*C+1,4*C+3]:
    for N in ab:
        E=sig[N]-2*N
        if E>C: continue
        tot+=1
        f=factor(N)
        unres=[(p,a) for p,a in f if p>B or a>B]
        if not unres: continue
        ov+=1
        lo=Fr(1); hi=Fr(1); F=1
        for p,a in f:
            if p>B: hi*=1+Fr(1,B)
            elif a>B: lo*=Ipa(p,B+1); hi*=Fr(p,p-1)
            else:
                v=Ipa(p,a); lo*=v; hi*=v; F*=p**a
        IN=Fr(sig[N],N)
        assert lo<=IN<=hi and 2<IN<=2+Fr(C,B) and N>B, N
        dropped=None
        if hi<=2 or lo>2+Fr(C,B): dropped='band'
        elif sig[F]>2*F: dropped='Fabund'
        elif sig[F]==2*F:
            fam=len(unres)==1 and unres[0][0]>B and unres[0][1]==1
            if fam and 2*F<=C: rec+=1; continue
            dropped='Fperfect'
        if dropped: bad.append((N,C,B,dropped))
        else: kept+=1
print('(N,C,B) solutions checked:',tot,' in overflow cells:',ov,' kept by pruning:',kept,' recognised as family:',rec,' unsound drops:',bad)
