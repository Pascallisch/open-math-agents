"""Independent rank-202 audit: one-at-a-time forced recursion and rational CF."""
import argparse,json,math,subprocess
from collections import Counter
from fractions import Fraction
from sympy import Rational
from sympy.ntheory.continued_fraction import continued_fraction_iterator,continued_fraction_convergents
p=argparse.ArgumentParser();p.add_argument('--gp',default='gp');p.add_argument('--budget',type=int,default=10000);a=p.parse_args();r=subprocess.run([a.gp,'-fq'],input='forprime(q=11,4701,if(q%3==2&&q!=23&&q!=41,print(q)));\n',text=True,capture_output=True,check=True);assert not r.stderr;P=list(map(int,r.stdout.split()));assert P[146]==1949
f=lambda p:p*p+p+1;Z=10**227;threshold=Fraction(Z-1,Z);C=Counter();open_cells=[];leaves=[]
def rec(i,left,W,S):
 if C['visited']>=a.budget:open_cells.append({'i':i,'left':left,'reason':'budget'});return
 C['visited']+=1
 if len(P)-i<left:C['insufficient']+=1;return
 take=P[i:i+left];last=P[-left:] if left else []
 ylo=math.prod(take);yhi=math.prod(last);best=Fraction(4*S*math.prod(f(t) for t in take),7*W*W*ylo*ylo);worst=Fraction(4*S*math.prod(f(t) for t in last),7*W*W*yhi*yhi)
 if best<=threshold:C['deficient']+=1;return
 if worst>=1:C['abundant']+=1;return
 if left==0 or i+left==len(P):
  K=7*(W*ylo)**2;sig=8*S*math.prod(f(t) for t in take);d=2*K-sig;assert d>0;disc=sig*sig+4*d*(sig-42);root=math.isqrt(disc)
  if root*root==disc and (sig+root)%(2*d)==0:
   z=(sig+root)//(2*d)
   if z>=Z:open_cells.append({'i':i,'left':left,'reason':'integer terminal','z':str(z)})
  C['terminal']+=1;return
 M=S//math.gcd(S,7);assert math.gcd(W,M)==1;res=(-3*pow(W*W,-1,M))%M;lo=math.isqrt(res)+(math.isqrt(res)**2<res);zfloor=max(Z,(lo+yhi-1)//yhi);alpha=Fraction(7*W*W,4*S)
 # Exact strict Legendre threshold using |alpha-b|<alpha/z and denominator y².
 if Fraction(alpha.numerator,alpha.denominator*zfloor)<Fraction(1,2*yhi**4):
  sq=[]
  for conv in continued_fraction_convergents(continued_fraction_iterator(Rational(alpha.numerator,alpha.denominator))):
   u,v=int(conv.p),int(conv.q)
   if v>yhi*yhi:break
   yy=math.isqrt(v)
   if yy*yy==v and ylo<=yy<=yhi and Fraction(u,v)<alpha:sq.append(yy)
  if not sq:C['cf_excluded']+=1;leaves.append({'i':i,'left':left,'kind':'cf'});return
 # Independently test forcing one candidate; its omission replaces it by the next largest-index input.
 t=P[i+left];best_without=best*Fraction(P[i]**2*f(t),f(P[i])*t*t)
 if best_without<=threshold:
  C['forced_one']+=1;rec(i+1,left-1,W*P[i],S*f(P[i]));return
 C['split']+=1;rec(i+1,left-1,W*P[i],S*f(P[i]));rec(i+1,left,W,S)
W=math.prod(P[:147]);S=math.prod(f(q) for q in P[:147]);rec(147,54,W,S)
print(json.dumps({'scope':'rank 202, conditional on first147, q201<=4701 and z>10^227','counts':dict(C),'unresolved':open_cells,'closed':not open_cells,'cf_leaf_count':len(leaves)},indent=2))
