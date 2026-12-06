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
 if den%2==0: return ('nonintegral',ps,exps,F,a)
 got=num*pow(den,-1,8)%8
 zz=[3*p-sum(ps) for p in ps]; scale=1
 while all(v%(2*scale)==0 for v in zz):scale*=2
 ww=[s.Rational(v,3*scale) for v in zz]; vv=sum(w*w for w in ww); uu=sum(w**3 for w in ww); A=vv/2; R0=uu/2; E=sum(ww[i]**2*eta[i] for i in range(3)); ss=sum(ww[i]*eta[i] for i in range(3)); f=s.Rational(F,2)
 expected=-f**2+6*f*(2*one-3)+18*f*E/A-12*f*R0*ss/A**2-3*f**2*R0**2/A**3
 en,ed=map(int,s.fraction(s.cancel(expected))); expected=en*pow(ed,-1,8)%8
 if got!=expected:return ('FAIL',D,ps,exps,F,got,expected)
for _ in range(100):
 D=4; ps=R.sample([7,11,13,17,19,23,25,29,31,35,37,41],3); exps=[R.randint(1,4) for _ in range(3)]; one=sum(e==1 for e in exps); C=R.choice([5,9,13,17,21,25,29,33]); F=4*(sum(ps)+one+3)-18*C
 if F==0:continue
 out=test(D,ps,exps,F)
 if out: print(out);break
else:print('all randomized mod8 examples passed')
