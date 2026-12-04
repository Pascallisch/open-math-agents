\\ Exact mod-9 genus-six Abel-Jacobi osculation. GP 2.17.2.
default(parisizemax,1000000000);
ck(b,msg)=if(!b,error(msg));
a=13;g=6;F=sum(j=0,a,x^j)-2*x;G=2^a*subst(F,x,x/2);X0=-2;Y0=128;
R=Mod(1,9);p3=Mod(1,3);Gt=subst(G,x,t-2);Yt=Y0*sqrt(R*Gt/Y0^2+O(t^100));
UQ=2^6*subst(polcyclo(14,x),x,x/2);VQ=8*x^4;
UC=x^4+4*x^2+8*x+16;VC=16*x^3-64*x;
ck((G-VQ^2)%UQ==0 && (G-VC^2)%UC==0,"global divisors");
liftv(u,v,w)={my(q=R*subst(u,x,t-2)^w,z=Mod(R*subst(v,x,t-2),q));if(w==0,return(0));for(i=1,3,my(v0=Mod(p3*lift(lift(z)),p3*lift(q))^-1,y0=Mod(R*lift(lift(v0)),q));z=(z+Mod(R*Gt,q)*y0*(2-z*y0))/2);z=lift(z);ck((z^2-Gt)%q==0,"lifted root");z;};
osc(n,u,v,w)={
 my(d=poldegree(u)*w,q=R*subst(u,x,t-2)^w,z=if(d,liftv(u,v,w),0),nj=n+g,pole=nj+d+g,kx=pole\2,ky=(pole-13)\2);
 my(M=matrix(nj+d,1+kx+ky+1),s);
 for(i=0,kx,if(i<nj,M[i+1,i+1]=1);if(d,s=(R*t^i)%q;for(j=0,d-1,M[nj+j+1,i+1]=lift(polcoef(s,j)))));
 for(i=0,ky,for(j=i,nj-1,M[j+1,kx+2+i]=lift(polcoef(Yt,j-i)));if(d,s=(t^i*z)%q;for(j=0,d-1,M[nj+j+1,kx+2+i]=lift(polcoef(s,j)))));
 my(M0=p3*M,H=matker(M0));ck(matsize(H)[2]==1,"kernel");my(k0=lift(H[,1]),piv=matindexrank(M0)[2],L=vecextract(M0,"..",piv)^-1);
 my(err=M*k0/3);ck(denominator(err)==1,"residue");my(delta=lift(-L*err));for(i=1,#piv,k0[piv[i]]+=3*delta[i]);ck(R*M*k0==Col(vector(nj+d)),"lift");
 my(c=R*k0,A=sum(i=0,kx,c[1+i]*t^i),B=sum(i=0,ky,c[2+kx+i]*t^i),raw=A^2-Gt*B^2,den=t^nj*q);ck(raw%den==0,"exact");
 my(U=(raw\den));U=U/pollead(U);ck(poldegree(U)==g && p3*lift(U)==p3*t^g,"shape");
 my(ss=vector(g,j,(-1)^j*polcoef(U,g-j)),h=vector(g,i,(X0+t)^(i-1)/(2*Yt)),J=vector(g,i,sum(j=1,g,(-1)^(j-1)*polcoef(h[i],j-1)*ss[j])));
 my(row=lift(p3*vector(g,i,lift(J[i])/3)));print("n ",n," w ",w," residual ",lift(U)," row ",row);row;
};
A=osc(70,1,0,0);B=osc(16,UQ,VQ,8);C=osc(58,UC,VC,8);
M=Mod(1,3)*matrix(3,6,i,j,[A,B,C][i][j]);print("rank ",matrank(M)," witness ",lift(M*[1,1,1,0,1,1]~));
ck(matrank(M)==3 && M*[1,1,1,0,1,1]~==[0,0,0]~,"annihilator");
Cpol=1+x+x^2+x^4+x^5;ck(subst(Cpol,x,1)%3 && subst(Cpol,x,-1)%3 && pollead(Cpol)%3,"disk evaluations");
CH=hyperellcharpoly(Mod(1,3)*G);ck(poldisc(G)%3 && polcoef(CH,11)==0 && subst(CH,x,1)==560,"finite groups");
print("Frobenius ",CH,". Four rational disks; the fourth has only a nonrational Weierstrass lift.");
