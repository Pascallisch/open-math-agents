default(parisizemax,1000000000);
a=13;g=6;G=2^a*subst(sum(i=0,a,x^i)-2*x,x,x/2);F=(1+O(3^6000))*G;
ck(ok,msg)=if(!ok,error(msg));
clean(f)={my(d=poldegree(f));while(d>=0 && polcoef(f,d)==0,d--);if(d<0,0,sum(i=0,d,polcoef(f,i)*x^i));};
remQ(f,u)=clean(divrem(f,u)[2]);
quot(f,u)=clean(divrem(f,u)[1]);
reducepair(U,V)={my(u=U,v=V,n);while(poldegree(u)>g,n=quot(F-v^2,u);u=n/pollead(n);v=remQ(-v,u));[u,v]};
twice(D)={my(u=D[1],v=D[2],e=quot(F-v^2,u));reducepair(u^2,v+u*lift(Mod(e,u)/Mod(2*v,u)))};
pl(C,D)={my(u=C[1],v=C[2],w=D[1],t=D[2]);reducepair(u*w,v+u*lift(Mod(t-v,w)/Mod(u,w)))};
mult(n,P)={my(B=vector(logint(n,2)+1),A=0);B[1]=P;for(i=2,#B,B[i]=twice(B[i-1]));forstep(i=#B,1,-1,if(bittest(n,i-1),if(A==0,A=B[i],A=pl(A,B[i]))));A};
P=[x+2,128];\\ D7 at a primitive 14th root, sqrt(-z)=z^4.
q=2^6*subst(polcyclo(14,x),x,x/2);
Q=[q,(8*x^4)%q];ck((Q[2]^2-G)%Q[1]==0,"Q");
getlog(C)={my(u=subst(C[1],x,t-2),v=subst(C[2],x,t-2),s=vector(g,j,(-1)^j*polcoef(u,g-j)));print("chart ",lift(Mod(1,9)*lift(u)));ck(poldegree(u)==g && lift(Mod(1,3)*lift(u))==t^g,"x residue");ck(lift(Mod(lift(polcoef(v,0)),3))==128%3,"y residue");my(seriesP=128*sqrt(subst(G,x,t-2)/128^2+O(t^g)));my(l=vector(g,i,sum(j=1,g,polcoef((t-2)^(i-1)/(2*seriesP),j-1)*(-1)^(j-1)*s[j])));lift(Mod(1,3)*lift(l/3));};
A=mult(566,P);print("P ",getlog(A));
D6=[(x+2)^6,subst(truncate(128*sqrt(subst(G,x,t-2)/128^2+O(t^6))),t,x+2)];B=pl(mult(560,Q),D6);print("Q ",getlog(B));
C=[x^4+4*x^2+8*x+16,16*x^3-64*x];ck((C[2]^2-G)%C[1]==0,"C");
CC=pl(mult(560,C),D6);print("C ",getlog(CC));
