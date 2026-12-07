import sympy as s
p,t=s.symbols('p t',integer=True,positive=True)
A=3*p-4;B=3*p-1; q=3*p**2-4*p-8
F=s.expand(B*p**3-A*(1+p+p**2+p**3))
C=72*p**3-p**2-297*p-228
assert F==p**2+p+4
assert s.expand(49*F-(7*p-12)*(3*F-(q+1)))==424
assert s.rem(C+F,q+1,p)==0
for f in (C-70*p**3, q+1-2*p**2, q-2*p**2, q*q-C, (70*p*p-1908*p)):
 assert all(c>=0 for c in s.Poly(s.expand(f.subs(p,t+37)),t).all_coeffs())
for p0 in (107,1019,10061):
 q0=int(q.subs(p,p0));C0=int(C.subs(p,p0));F0=int(F.subs(p,p0))
 assert s.isprime(p0) and s.isprime(q0) and 0<C0<q0*q0
 assert C0%(q0+1)!=0 and 424%s.gcd(F0,q0+1)==0
 print('formal p,q,C,q²,F,gcd:',p0,q0,C0,q0*q0,F0,s.gcd(F0,q0+1))
print('polynomial identities and p>=37 inequalities checked')
