\\ Exact Cantor multiples and the linear 3-adic logarithm at 2P.
F=x^5+x^4+x^3+x^2-x+1;
g=32*subst(F,x,x/2);
X0=-2;Y0=8;
check(ok,msg)=if(!ok,error(msg));
check(subst(g,x,X0)==Y0^2 && poldisc(g)%3!=0,"point and good reduction");
print("minimal discriminant of quadratic twist ",hyperellminimaldisc(2*F));
print("Igusa invariants ",genus2igusa(2*F));
print("bounded affine point search ",hyperellratpoints(2*F,10^5));
print("characteristic polynomial at 3 ",hyperellcharpoly(Mod(1,3)*g));
check(subst(hyperellcharpoly(Mod(1,3)*g),x,1)==5,"Jacobian order");
u=(x-X0)^2;v=Y0+subst(deriv(g),x,X0)/(2*Y0)*(x-X0);
{for(k=3,7,
  my(a=subst(u,x,X0),z);
  if(k==3,
    z=v+polcoef(subst(g-v^2,x,x+X0),2)/(2*Y0)*(x-X0)^2,
    check(a!=0,"unexpected repeated support");z=v+(Y0-subst(v,x,X0))/a*u
  );
  check((g-z^2)%(u*(x-X0))==0,"invalid interpolation");
  my(w=(g-z^2)/(u*(x-X0)));u=w/pollead(w);v=(-z)%u;
  check((g-v^2)%u==0 && poldegree(u)==2,"Cantor reduction")
)};
s=[-polcoef(u,1)-2*X0,subst(u,x,X0)];
check(lift(Mod(1,9)*s)==[6,3],"linear formal coordinates");
h0=1/(2*Y0);h1=-subst(deriv(g),x,X0)/(4*Y0^3);
loglin=[h0*s[1]-h1*s[2],X0*h0*s[1]-(h0+X0*h1)*s[2]];
check(lift(Mod(1,3)*(loglin/3))==[1,0],"tangent log");
print("s1,s2 mod 9 ",lift(Mod(1,9)*s));print("log(5D)/3 mod 3 ",lift(Mod(1,3)*(loglin/3)));
print("C(Q) = infinity, (-2,+8), (-2,-8) on monic model.");
