import sympy as s
p=s.symbols('p',integer=True,positive=True)
A=5*p-8;B=5*p-3;q=(B*(p-1)-9)/3
sigma_p3=1+p+p**2+p**3
sigma_q2=1+q+q**2
C=s.factor(A*sigma_p3*sigma_q2-B*p**3*q**2)
expected=(10*p**4+394*p**3-449*p**2-657*p-216)/9
assert s.simplify(C-expected)==0
print('representative C polynomial:',C)
for p0 in (61,1069,1000249):
 A0=int(A.subs(p,p0));B0=int(B.subs(p,p0));q0=int(q.subs(p,p0));P=p0**3;Q=q0**2
 c=A0*int(s.divisor_sigma(P*Q))-B0*P*Q
 assert s.isprime(p0) and s.isprime(q0) and c==int(expected.subs(p,p0)) and c>p0**4
 assert A0*int(s.divisor_sigma(P//p0*Q))<B0*(P//p0)*Q
 assert A0*int(s.divisor_sigma(P*(Q//q0)))<B0*P*(Q//q0)
 D=B0-A0;lam=D*p0-B0;J=A0*p0*q0-B0*(p0-1)*(q0-1)
 U=J*p0**3-A0*q0
 H=D*(D+lam)*p0**2+A0*((D+lam)*p0-lam+J)
 assert (D,lam,J)==(5,3,9)
 assert U*q0**2==A0*(p0**4-1)+c*(p0-1)*(q0-1)
 assert (D**2-lam*J)*p0**3==H-lam*U
 print('p,q,C:',p0,q0,c,'strict crossing and identities pass')
