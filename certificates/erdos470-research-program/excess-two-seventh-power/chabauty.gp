e=7; genus=(e-1)/2; F=sum(k=0,e,x^k)-2*x; g=2^e*subst(F,x,x/2); X0=-2;Y0=16; p=5;
check(ok,msg)=if(!ok,error(msg));
check(subst(g,x,X0)==Y0^2 && poldisc(g)%5 != 0,"point and good reduction");
frob=hyperellcharpoly(Mod(1,5)*g); print("Frobenius polynomial mod 5 ",frob);
check(subst(frob,x,1)==80 && 6+polcoef(frob,5)==3,"finite-field counts");
found=0;
Vser=Y0*sqrt(subst(g,x,X0+'t)/Y0^2+O('t^(e+1)));
u=(x-X0)^genus; v=sum(j=0,genus-1,polcoef(Vser,j)*(x-X0)^j);
print("initial ",[u,v]);
{for(k=genus+1,83,
 my(z,a=subst(u,x,X0));
 if(k==genus+1,z=v+polcoef(Vser,genus)*(x-X0)^genus,z=v+(Y0-subst(v,x,X0))/a*u);
 my(w=(g-z^2)/(u*(x-X0))); if(type(w)!="t_POL",error("not polynomial"));u=w/pollead(w);v=(-z)%u;
 if(valuation(content(u),p)<0 || valuation(content(v),p)<0,next());
 if(Mod(1,p)*u!=Mod(1,p)*(x-X0)^genus || Mod(subst(v,x,X0)-Y0,p)!=0,next());
 my(tu=subst(u,x,X0+'t),s=vector(genus,j,(-1)^j*polcoef(tu,genus-j)));
 check(k==83 && lift(Mod(1,25)*s)==[15,15,15],"symmetric coordinates");
 print(k," s mod25 ",lift(Mod(1,25)*s));
 my(loglin=vector(genus,i,sum(j=1,genus,(-1)^(j-1)*polcoef((X0+'t)^(i-1)/(2*Vser),j-1)*s[j])));
 check(lift(Mod(1,5)*(loglin/5))==[4,2,0],"logarithm");
 print("log vector mod5 ",lift(Mod(1,5)*(loglin/5)));found=1;break
)};
check(found,"no logarithm");print("C(Q) consists of infinity and (-2,+16),(-2,-16).");
