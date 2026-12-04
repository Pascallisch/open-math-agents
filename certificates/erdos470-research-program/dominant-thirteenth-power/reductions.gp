a=13;g=6;f=Mod(1,3)*2^a*subst(sum(i=0,a,x^i)-2*x,x,x/2);
red(u,v)={my(w);while(poldegree(u)>g,w=(f-v^2)/u;u=w/pollead(w);v=(-v)%u);[u,v%u]};
add(A,B)={my(u=A[1],v=A[2],w=B[1],z=B[2],b1=gcdext(u,w),b2=gcdext(b1[3],v+z),d=b2[3],U=u*w/d^2,V=(b2[1]*(b1[1]*u*z+b1[2]*w*v)+b2[2]*(v*z+f))/d);red(U,V%U)};
P=Mod(1,3)*[x+2,128];Q=Mod(1,3)*[2^6*subst(polcyclo(14,x),x,x/2),8*x^4];C=Mod(1,3)*[x^4+4*x^2+8*x+16,16*x^3-64*x];
Oj=Mod(1,3)*[1,0];A=Oj;pts=List();for(i=0,560,if(i && A==Oj,print("ord P ",i);break);listput(pts,A);A=add(A,P));
for(k=1,2,B=[Q,C][k];A=Oj;for(j=1,10,A=add(A,B);for(i=1,#pts,if(add(pts[i],A)==Oj,print("k ",k," j ",j," i ",i-1);break(2)))));
