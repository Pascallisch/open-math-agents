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
 got=num*pow(den,-1,9)%9; A=3*sum(p*p for p in ps)-sum(ps)**2; B=s.prod(3*p-sum(ps) for p in ps); L=3*sum(e*p for e,p in zip(eta,ps))-sum(eta)*sum(ps); J=sum(e*(3*p-sum(ps))**2 for e,p in zip(eta,ps)); K=-36+12*one-one**2+3*M; formula=D**2*(s.Rational(A,2)-L+s.Rational(K,2))-s.Rational(F**2,4)+s.Rational(3*D*F*(2*one-3),4)+s.Rational(3*D*F*J,2*A)-s.Rational(D*F*B,2*A)-s.Rational(D*F*B*L,A**2)-s.Rational(F**2*B**2,2*A**3);
 if s.cancel(a-formula)!=0:return ('EXACT FAILURE',a,formula);
 expected=3*D*D*(one+s.Rational(M,2)+s.Rational(one*sum(e*p for e,p in zip(eta,ps)),sum(ps))); en,ed=map(int,s.fraction(expected)); expected=en*pow(ed,-1,9)%9
 if got!=expected:return ('FAIL',D,ps,exps,F,got,expected)
for _ in range(100):
 D=R.choice([1,2,4,5,7,8]); ps=[R.choice([1,2,4,5,7,8,10,11]) for _ in range(3)]; exps=[R.randint(1,4) for _ in range(3)]; one=sum(e==1 for e in exps)
 if sum(ps)%3==0:continue
 F=(D*(sum(ps)+one+3))%9
 if F==0:F=9
 out=test(D,ps,exps,F)
 if out: print(out);break
else:print('all randomized eligible examples passed')
