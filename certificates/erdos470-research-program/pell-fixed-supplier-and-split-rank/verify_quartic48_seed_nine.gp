\\ Independent polynomial quotient arithmetic for the entire nine-Euler-block existence proof.
default(parisizemax,500000000);
tsv(file)=apply(eval,strsplit(readstr(file)[1]," "));

coord(t,X,Y,a,b,n,q)={
  my(z=Mod(Mod(1,q)*(a%q+(b%q)*x),x^2-t)^n);
  z=lift(z*Mod(Mod(1,q)*(X+Y*x),x^2-t));
  [lift(polcoef(z,0))%q,lift(polcoef(z,1))%q];
};

verify()={
  my(raw=readvec("quartic48-seed-nine-index.gp"),n=raw[1],D=raw[2]);
  my(w=tsv("quartic48-seed-primes-100000-full-unit.tsv"));
  my(core=tsv("quartic48-seed-second-full-unit-100000.tsv"));
  my(extra=tsv("quartic48-seed-1709-f18-unit.tsv"));
  my(u=w[1],t=u^2-5,p=1709,Q=(p^19-1)/(p-1),G=Q+1);
  my(mandatory=[19,13499,26171,44171,52571,67931,75731]);
  my(expected=Set(concat(mandatory,[p])),found=List(),ct=0);
  my(S=(t+1)*prod(j=1,#mandatory,mandatory[j]^2+mandatory[j]+1),mn=3*S);
  my(v,a=core[3],b=core[4]);
  if(w[2]!=36606346 || core[2]!=w[2] || extra[2]!=w[2],error("full period"));
  v=coord(t,u,1,a,b,n,mn);
  if((6*v[1]^2-8*v[1]-12)%mn || coord(t,1,0,a,b,D,mn)!=[1,0],error("previous output"));
  v=coord(t,u,1,a,b,n,t);
  if(v[2]==0 || coord(t,1,0,a,b,D,t)!=[1,0],error("exceptional input"));
  for(j=1,#mandatory,
    my(s=mandatory[j],q=s^2);
    v=coord(t,u,1,a,b,n,q);
    if(v[2]%s || v[2]==0 || coord(t,1,0,a,b,D,q)!=[1,0],error("complete squared input"));
  );
  forprime(l=7,100000,
    my(h=l-kronecker(t,l));
    if(D%h,error("unpreserved local group"));
    v=coord(t,u,1,w[3],w[4],n%h,l);
    if((v[1]^2-t*v[2]^2-5)%l || ((v[1]+1)*(v[1]+2)*(3*v[1]+5))%l==0,error("small prime"));
    if(v[2]==0,listput(found,l));
    ct++;
  );
  if(Vec(found)!=expected || ct!=9589,error("whole low support"));
  a=extra[3];b=extra[4];
  v=coord(t,u,1,a,b,n,p^10);
  if(v[2]!=p^9 || coord(t,1,0,a,b,D,p^10)!=[1,0],error("1709 valuation"));
  if(!isprime(Q) || kronecker(t,Q)!=-1 || S%Q==0,error("large retained prime"));
  my(i=ffgen(Mod(1,Q)*(x^2-t),'w),eta=(a%Q)+(b%Q)*i);
  my(fac=factor(G),g=gcd(D,G));
  if(eta^G!=1 || g!=18856,error("large group"));
  for(j=1,matsize(fac)[1],if(!isprime(fac[j,1]) || eta^(G/fac[j,1])==1,error("unit order")));
  my(point=(u+i)*eta^n,sq=sqrt(Mod(22,Q)),ok=0);
  forstep(j=-1,1,2,
    my(X=(2+j*sq)/3,T=sqrt((X^2-5)/t));
    forstep(k=-1,1,2,
      my(candidate=lift(X)+lift(k*T)*i);
      if((candidate/point)^(G/g)==1,ok++);
    )
  );
  if(ok!=1,error("signed target count"));
  print([ct,Vec(found),S*Q,g,ok]);
};
verify();
