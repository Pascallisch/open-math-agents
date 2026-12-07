\\ Exact unconditional quartic Thue equations. Set the flag to 1 for proven field data.
default(parisizemax, 500000000);
{a=3; b=1;
for(k=0,3,
  f=b*(x^4+42*x^2+49)+a*(4*x^3+28*x);
  T=thueinit(f,1);
  print("k=",k," a=",a," b=",b," irreducible=",polisirreducible(f));
  forstep(n=-1,1,2,
    sol=thue(T,n); print("rhs=",n," solutions=",sol);
    for(j=1,#sol,
      u=sol[j][1]; v=sol[j][2]; h=abs(u^2-7*v^2);
      print("  root=",h," positive sigma required=",sqrtint(2*h^4+7))));
  [a,b]=[8*a+21*b,3*a+8*b]);}
