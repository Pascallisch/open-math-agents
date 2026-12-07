\\ Independent sign convention: (3-sqrt(7))(8-3sqrt(7))^k.
default(parisizemax,500000000);
{a=3; b=-1;
for(k=0,3,
 f=b*(x^4+42*x^2+49)+a*(4*x^3+28*x);
 print("k=",k," a=",a," b=",b," irreducible=",polisirreducible(f));
 T=thueinit(f,1);
 forstep(n=-1,1,2,
  sol=thue(T,n); print("rhs=",n," solutions=",sol);
  for(j=1,#sol,
   u=sol[j][1]; v=sol[j][2]; h=abs(u^2-7*v^2);
   c=sqrtint(2*h^4+7);
   if(c^2!=2*h^4+7,error("quartic norm check failed"));
   print("  root=",h," candidate sigma=",c)));
 [a,b]=[8*a-21*b,-3*a+8*b]);}
