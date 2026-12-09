"""Exact test: for p > s/D+1 (so L=Dp-2A>0, delta=p-s/D>1), is rho=be/al > 1, and is the candidate r prime?
Also test whether N/Z is a perfect power of r.  N = be - 6D(r-1)."""
import sys, json, time
sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime, is_prime
from core1 import A_of
from alt1 import S,E
from fractions import Fraction as Fr
out=[]
for b in [1,4,9]:
  A,s,D=A_of(b); T=s//D
  p=next_prime(T+1)   # skip p <= s/D+1
  n=0; rprime=0; rho_le1=0; power=0; Zle0=0; t0=time.time()
  minratio=None
  while p<=T+3_000_000:
    L=D*p-2*A; assert L>0
    for a in [2,3,4,6,10]:
      Ea=E(D,s,p,a); al=D*Ea; be=s*D*S(p,a)
      assert Ea>0
      rho=Fr(int(be),int(al))
      if rho<=1: rho_le1+=1
      r=be//al+1; Z=be-al*(r-1)
      if Z<=0: Zle0+=1
      if is_prime(r): rprime+=1
      N=be-6*D*(r-1)
      if Z>0 and N>0 and N%Z==0:
        M=N//Z; c=2
        while r**c<=M:
          if r**c==M: power+=1
          c+=1
      q=float(rho/int(p)**2)
      minratio=q if minratio is None else min(minratio,q)
      n+=1
    p=next_prime(p)
  rec=dict(b=b,pairs=n,rho_le_1=rho_le1,Z_le_0=Zle0,r_prime=rprime,N_over_Z_is_r_power=power,min_rho_over_p2=minratio,sec=round(time.time()-t0,1))
  print(json.dumps(rec)); out.append(rec)
open('z9.jsonl','w').write(''.join(json.dumps(r)+'\n' for r in out))
