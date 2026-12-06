import sympy as s
from random import Random
from fractions import Fraction
n=s.symbols('n');R=Random(82)
def test(D, ps, exps, F):
 one=sum(e==1 for e in exps); eta=[int(e>=2) for e in exps]; kappa=[int(e>=3) for e in exps]; Z=[s.Rational(3*p-sum(ps),3) for p in ps]; v=s.Rational(F-D*(one+3),3); x=[n*z+v for z in Z]; S=[None]+[sum(a**j for a in x) for j in range(1,5)]; L1=2*S[1]+2*sum(a*b for a,b in zip(x,eta)); L2=sum(x[i]**2+x[i]*x[j]+x[j]**2 for i in range(3) for j in range(i+1,3))+3*sum(x[i]**2*eta[i] for i in range(3)); M=1+2*sum(eta)+sum(kappa)
 P=s.expand((S[2]-D*L1+D*D*M)/6-s.Rational(9,2)*D*D); Q=s.expand((D*L2-S[3])/36); H=s.expand(S[4]/216)
 part=lambda A,B:s.div(A,B,n)[0]
 Cstar=P/F+part(Q,P)+F*part(H,P**2)-F*part(Q**2,P**3)
 a=s.cancel(9*F*Cstar.subs(n,D)); num,den=map(int,s.fraction(a));
 if den%3==0: return ('nonintegral',ps,exps,F,a)
 got=num*pow(den,-1,9)%9; rho=sum(ps)//3; z=[p-rho for p in ps]; scale=1
 while all(v%(scale*3)==0 for v in z):scale*=3
 w=[v//scale for v in z]
 if any(v%3==0 for v in w):
  bracket=s.Rational(one**2+one*rho)+s.Rational(M,2)
 else:
  a=w[0]%3; bb=[(v-a)//3 for v in w]; J=sum(x*y for x,y in zip(eta,bb)); G=sum(b*b for b in bb); bracket=one+s.Rational(M,2)+one*(s.Rational(2*J,a)+s.Rational(sum(eta)*G,a*a))
 expected=3*D*D*bracket; en,ed=map(int,s.fraction(expected)); expected=en*pow(ed,-1,9)%9
 if got!=expected:return ('FAIL',D,ps,exps,F,got,expected)
for _ in range(100):
 D=R.choice([1,2,4,5,7,8]); ps=[R.choice([1,2,4,5,7,8,10,11,13,14,16,17]) for _ in range(3)]; exps=R.choice([[1,1,2],[1,2,2],[1,2,3],[1,3,3],[1,1,3]])
 if sum(ps)%3 or len(set(ps))<3:continue
 one=sum(e==1 for e in exps); F=(D*(sum(ps)+one+3))%9
 if F==0:F=9
 out=test(D,ps,exps,F)
 if out: print(out);break
else:print('all eligible examples passed')
