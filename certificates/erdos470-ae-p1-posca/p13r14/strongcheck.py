"""Independent pure-Python count of strong-filter slots on a slice (weak classes mod 12612600 = 8*9*25*49*13*11,
then the remaining 14 moduli 17..71 from p13reduce.proj), compared against the C p13arm slot count on the same slice."""
import sys, p13reduce as R
from math import prod
ai=0 if sys.argv[1]=='r' else 1; lo,hi=int(sys.argv[2]),int(sys.argv[3])
weak=[8,9,25,49,13,11]; Mw=prod(weak)
sets={m:set(R.proj[m][ai]) for p,m in R.PP}
cls=[x for x in range(Mw) if all(x%m in sets[m] for m in weak)]
rest=[m for p,m in R.PP if m not in weak]
tabs=[(m,bytes(1 if i in sets[m] else 0 for i in range(m))) for m in rest]
cnt=0; base=lo-lo%Mw
while base<=hi:
    for c in cls:
        v=base+c
        if v<lo or v>hi: continue
        for m,tb in tabs:
            if not tb[v%m]: break
        else: cnt+=1
    base+=Mw
print(f"python strong slots arm={sys.argv[1]} lo={lo} hi={hi}: {cnt}")
