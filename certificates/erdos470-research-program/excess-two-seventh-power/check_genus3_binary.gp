\\ Binary Cantor scalar multiplication and exact Newton trace audit for the scout's septic.
F=2^7*subst(sum(k=0,7,x^k)-2*x,x,x/2);
reducepair(U,V)={my(u=U,v=V,n);while(poldegree(u)>3,n=(F-v^2)/u;if(type(n)!="t_POL",error("inexact reduction"));u=n/pollead(n);v=(-v)%u);if((F-v^2)%u,error("invalid Mumford pair"));[u,v]};
twice(C)={my(u=C[1],v=C[2],err=(F-v^2)/u,s);if(type(err)!="t_POL",error("bad lift"));s=lift(Mod(err,u)/Mod(2*v,u));reducepair(u^2,v+u*s)};
pluspair(C,D)={my(u=C[1],v=C[2],w=D[1],t=D[2],s);if(poldegree(gcd(u,w))>0,error("overlapping supports at binary addition"));s=lift(Mod(t-v,w)/Mod(u,w));reducepair(u*w,v+u*s)};
P=[x+2,16];B=vector(7);B[1]=P;for(j=2,7,B[j]=twice(B[j-1]));
C=pluspair(pluspair(pluspair(B[7],B[5]),B[2]),P);
Q=subst(C[1],x,x-2);S=vector(3,j,(-1)^j*polcoef(Q,3-j));
if(lift(S*Mod(1,25))!=[15,15,15],error("wrong formal branch"));
if(lift(Mod(1,5)*subst(C[2],x,-2))!=1,error("wrong ordinates"));
nwt=vector(5);for(j=1,5,nwt[j]=sum(i=1,min(j-1,3),(-1)^(i-1)*S[i]*nwt[j-i])+if(j<=3,(-1)^(j-1)*j*S[j],0));
if(valuation(nwt[5],5)<3,error("fifth trace denominators"));
Y=sqrt(subst(F,x,-2+'t)/256+O('t^6))*16;
J=vector(3,i,sum(j=1,5,polcoef((-2+'t)^(i-1)/(2*Y),j-1)*nwt[j]/j));
print("binary 83P; shifted symmetric coefficients modulo 25 ",lift(S*Mod(1,25)));
print("Newton power traces modulo 125 ",lift(nwt*Mod(1,125)));
print("log(80P) modulo 25 ",lift(J*Mod(1,25)));
if(lift(J*Mod(1,25))!=[20,10,0],error("unexpected logarithm"));
