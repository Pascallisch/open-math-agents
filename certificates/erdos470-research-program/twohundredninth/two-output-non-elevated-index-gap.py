from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
f=(Path(__file__).resolve().parents[1]/'twohundredeighth/two-output-cores.py');exec(f.read_text().split("if __name__=='__main__':")[0]);C=F(99999,50000);L,R=317,19531;B0=slope(L,R);U=B0*F(5,4);bd=C/(C-U);print('maxp',float(bd));out=[];best=(F(0),None)
for p in range(3,int(bd)+2,2):
 if p==5 or not prime(p):continue
 A=sorted(set(S)-{p,5})
 for z in range(1<<len(A)):
  ss=[A[i] for i in range(len(A)) if z>>i&1]
  fs=[(t,1) for t in ss]+[(5,6),(p,floor_it(p,L))]
  # no deficient number has a nondeficient divisor
  if E(fs)>=0:continue
  cap=base(ss)*tail(L,R)*F(5,4)*F(p,p-1)
  if cap>best[0]:best=(cap,(p,ss,fs))
  if cap>=C:out.append((p,ss,float(cap),fs))
print('max',float(best[0]),best[1]);print('bad',len(out));print(*out,sep='\n')
