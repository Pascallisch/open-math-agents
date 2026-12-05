\\ Replay complete primality certificates and actual multiplicative arithmetic.
default(parisizemax,800000000);
a=5581;A=5504;v=11011;n=113785436018129591595012179047;
u=a^2*(4*v*n^2-1);z=abs(n*(3-A*u-4*v*n^2));H=(A*a^2+1)*(v*n^2*(A*a^2+1)-1)/a^4;
m=2*H*u+4-v;p=2*v*z^2+u;q=u*m*(m-1)+3*m-2-2*H;
F=[84888527,1873505441,715455656521,318086502364730633,307338763447522918892271676329767041124851763026795238081];
if(vecprod(F)!=z || vecmin(F)<=3003^2 || !vecmin(apply(isprime,F)),error("incorrect factors of z"));
C=readvec("cofactor-stationary-mixed-primecards.gp.dat");
if(#C!=2,error("incomplete cards"));
for(i=1,2,k=C[i][2];if(C[i][1]!=[p,q][i] || k[1][1]!=[p,q][i] || !primecertisvalid(k),error("bad ECPP")));
V=3003^2;j=u+1-(2*H+v-2);S=2*V-819;
actual=S*prod(i=1,#F,F[i]^2+F[i]+1)*(p^2+p+1)*(q+1)-2*V*z^2*p^2*q;
if(actual>=0 || q<=p*V || j<1 || j>u,error("sign or endpoint"));
R=readvec("cofactor-stationary-mixed-rejected-primecards.gp.dat");
if(#R!=4,error("incomplete rejection cards"));
verify_rejected(k)={
  my(ind=[198,58424][k],nr=87377714703109948283167+641564698349167146784230*ind,ur=a^2*(4*v*nr^2-1),zr=nr*(3-A*ur-4*v*nr^2),hr=(A*a^2+1)*(v*nr^2*(A*a^2+1)-1)/a^4,mr=2*hr*ur+4-v,pair=[2*v*zr^2+ur,ur*mr*(mr-1)+3*mr-2-2*hr],c);
  if(zr%[1723,29167][k],error("rejection divisor"));
  for(i=1,2,c=R[2*k+i-2];if(c[1]!=pair[i] || c[2][1][1]!=c[1] || !primecertisvalid(c[2]),error("bad rejected-pair prime")));
};
verify_rejected(1);verify_rejected(2);
print([F,apply(k->#k[2],C),[logint(p,10)+1,logint(q,10)+1],sign(actual),(z^2-1)%22021,apply(k->#k[2],R)]);
