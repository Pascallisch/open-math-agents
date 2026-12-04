\\ Degree-nine curve, local Abel-Jacobi logarithms via Riemann-Roch.
default(parisizemax,1000000000);
a=9;F=sum(k=0,a,x^k)-2*x;G=2^a*subst(F,x,x/2);
X0=-2;Y0=32;p=3;prec=2;pk=p^prec;
check(ok,msg)=if(!ok,error(msg));
H=hyperellcharpoly(Mod(1,p)*G);
check(poldisc(F)%p && p+1+polcoef(H,7)==5 && subst(H,x,1)==127,"finite field");
print("Frobenius ",H);
uD=[1,x-2,x^4-2*x^3+4*x^2-8*x+16];vD=[0,64,-4*x^3];
Q=Mod(1,pk);seriesP=Y0*sqrt(Q*subst(G,x,X0+t)/Y0^2+O(t^141));
for(i=2,3,check((vD[i]^2-G)%uD[i]==0,"rational Jacobian divisor"));
\\ Work in the variable t=X-X0. Impose n jets at P, then one simple
\\ congruence modulo the Mumford u polynomial of the extra divisor.
jets(n,idx,pole)={
 my(ud=subst(uD[idx],x,t+X0),vd=subst(vD[idx],x,t+X0),d=poldegree(ud));
 my(kx=pole\2,ky=(pole-9)\2,mat=matrix(n+d,1+kx+max(ky+1,0)));
 for(k=0,kx,if(k<n,mat[k+1,k+1]=1);if(d,my(z=(t^k)%ud);for(j=0,d-1,mat[n+1+j,k+1]=polcoef(z,j))));
 for(k=0,ky,for(j=k,n-1,mat[j+1,2+kx+k]=polcoef(seriesP,j-k));if(d,my(z=(vd*t^k)%ud);for(j=0,d-1,mat[n+1+j,2+kx+k]=polcoef(z,j))));
 lift(Q*mat);
};
\\ A principal divisor nP + D -(n+deg D) infinity has one function
\\ modulo 3 with pole order at most n+deg D.
getn(idx)={
 if(idx==1,return(127));
 my(d=poldegree(uD[idx]));
 for(n=5,126,if(matsize(matker(Mod(1,p)*jets(n,idx,n+d)))[2],return(n)));error("relation");
};
getlog(idx)={
 my(n=getn(idx),d=poldegree(uD[idx]),nj=n+4,pole=nj+d+4,M=jets(nj,idx,pole),M0=Mod(1,p)*M,K=matker(M0));
 check(matsize(K)[2]==1,"non-special");
 my(k0=lift(K[,1]),piv=matindexrank(M0)[2],inv=vecextract(M0,"..",piv)^-1);
 for(j=1,prec-1,my(err=M*k0/p^j);check(denominator(err)==1,"kernel lift");my(delta=lift(-inv*err));for(l=1,#piv,k0[piv[l]]+=p^j*delta[l]));
 my(c=Q*k0,kx=pole\2,ky=(pole-9)\2);
 my(A=sum(i=0,kx,c[1+i]*t^i),B=sum(i=0,ky,c[2+kx+i]*t^i),ud=Q*subst(uD[idx],x,t+X0));
 my(den=t^nj*ud,f=A^2-subst(G,x,t+X0)*B^2);
 check(f%den==0,"exact residual");my(U=(f\den));U=U/pollead(U);check(poldegree(U)==4 && Mod(1,p)*lift(U)==Mod(1,p)*t^4,"known reduction");
 my(s=vector(4,j,(-1)^j*polcoef(U,4-j)),h=vector(4,i,(X0+t)^(i-1)/(2*seriesP)));
 my(lin=vector(4,i,sum(j=1,4,(-1)^(j-1)*polcoef(h[i],j-1)*s[j])));
 my(v=lift(Mod(1,p)*vector(4,i,lift(lin[i])/p)));
 print("index ",idx," n ",n," residual ",lift(U)," log/3 mod3 ",v);
 v;
};
L=matrix(2,4);for(i=1,2,L[i,]=getlog(i));
check(L==[2,0,2,1;1,2,0,2] && matrank(Mod(1,p)*L)==2,"two independent logarithms");
coef=[0,2,1,1]~;check(Mod(1,p)*L*coef==[0,0]~,"annihilator");
for(x0=1,2,check(Mod(sum(j=0,3,coef[j+1]*x0^j),p)!=0,"finite disks"));
check(coef[4]%p && H!=0,"infinity disk");
print("C(Q): infinity and (-1, +/-1), (1, +/-2) in original parameters.");
