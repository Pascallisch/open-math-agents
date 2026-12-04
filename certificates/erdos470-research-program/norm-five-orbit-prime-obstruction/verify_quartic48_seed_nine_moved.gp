\\ Independently certify signed-product acceptance on the actual A-18 refinements.
default(parisizemax,500000000);
tsv(file)=apply(eval,strsplit(readstr(file)[1]," "));
coord(t,X,Y,a,b,n,q)={
  my(z=Mod(Mod(1,q)*(a%q+(b%q)*x),x^2-t)^n);
  z=lift(z*Mod(Mod(1,q)*(X+Y*x),x^2-t));
  [lift(polcoef(z,0))%q,lift(polcoef(z,1))%q];
};
check()={
  my(indices=readstr("quartic48-seed-nine-moved-roster.tsv"),n=0);
  for(j=1,#indices,my(row=strsplit(indices[j]," "));if(row[1]=="A-18",n=eval(row[2])));
  if(!n,error("no chosen A-18"));
  my(D=readvec("quartic48-seed-nine-index.gp")[2]*309671,B=10^7);
  my(w=tsv("quartic48-seed-second-full-unit-100000.tsv"));
  my(e=tsv("quartic48-seed-1709-f18-unit.tsv"),ne=tsv("quartic48-seed-nine-moved-extra-unit.tsv"));
  my(u=w[1],t=u^2-5,a=w[3],b=w[4],p=20000159,ell=16863787,bad=1751821);
  my(mandatory=[19,13499,26171,44171,52571,67931,75731],Q=(1709^19-1)/1708,G=Q+1);
  my(S=(t+1)*prod(j=1,#mandatory,mandatory[j]^2+mandatory[j]+1),q=3*S,v);
  if(e[2]!=36606346||ne[2]!=e[2]||w[2]!=e[2],error("positive period"));
  v=coord(t,u,1,a,b,n,q);
  if((6*v[1]^2-8*v[1]-12)%q || coord(t,1,0,a,b,D,q)!=[1,0],error("joint previous divisor sum"));
  if(coord(t,u,1,a,b,n,t)[2]==0 || coord(t,1,0,a,b,D,t)!=[1,0],error("t input"));
  for(j=1,#mandatory,
    q=mandatory[j]^2;
    v=coord(t,u,1,a,b,n,q);
    if(v[2]%mandatory[j] || !v[2] || coord(t,1,0,a,b,D,q)!=[1,0],error("squared input"));
  );
  q=1709^10;v=coord(t,u,1,e[3],e[4],n,q);
  if(v[2]!=1709^9 || coord(t,1,0,e[3],e[4],D,q)!=[1,0],error("18th power"));
  if(!isprime(bad)||!isprime(p)||!isprime(ell)||!isprime(Q)||S%Q==0,error("prime certificates"));
  v=coord(t,u,1,ne[3],ne[4],n,bad);
  if((v[1]+1)*(v[1]+2)*(3*v[1]+5)*v[2]%bad==0 || coord(t,1,0,ne[3],ne[4],D,bad)!=[1,0],error("old supplier obstruction"));
  my(o=p-kronecker(t,p),M=lcm(G,p*o),W=Mod(D,M));
  forprime(k=2,B+1,
    my(kp=k);
    while(kp*k<=B+1,kp*=k);
    W*=kp;
  );
  W=lift(W);
  my(rho=p*o/gcd(W,p*o),gg=gcd(W*rho,G),shift=6948837);
  if(gg!=8*2357*309671 || gcd(Q,S)>1,error("subgroup overlap or common output"));
  if(coord(t,1,0,ne[3],ne[4],(W*rho)%(p*o),p^2)!=[1,0],error("tenth prime period"));
  my(z0=coord(t,u,1,ne[3],ne[4],n%(p*o),p^2));
  my(z1=coord(t,u,1,ne[3],ne[4],(n+shift*W)%(p*o),p^2));
  if(z0[2]%p==0 || z1[2]%p || !z1[2],error("paired valuation"));
  if((p^2+p+1)%ell || kronecker(22,ell)!=-1 || ell==2 || ell==3,error("signed rejection"));
  my(i=ffgen(Mod(1,Q)*(x^2-t),'w),eta=(e[3]%Q)+(e[4]%Q)*i,fac=factor(G));
  if(kronecker(t,Q)!=-1 || eta^G!=1,error("Q group"));
  for(j=1,matsize(fac)[1],if(!isprime(fac[j,1]) || eta^(G/fac[j,1])==1,error("Q order")));
  my(targets=List(),sq=sqrt(Mod(22,Q)));
  forstep(s=-1,1,2,
    my(X=(2+s*sq)/3,T=sqrt((X^2-5)/t));
    forstep(h=-1,1,2,listput(targets,lift(X)+lift(h*T)*i));
  );
  my(tallies=List());
  for(k=0,1,
    my(pt=(u+i)*eta^((n+k*shift*W)%G));
    my(yes=select(z->(z/pt)^(G/gg)==1,Vec(targets)));
    if(#yes!=1,error("incomplete Q target"));
    listput(tallies,#yes);
  );
  print(["A-18",S*Q,bad,v,p,z0[2]%p,z1[2],ell,kronecker(22,ell),rho,gg,Vec(tallies)]);
};
check();
