\\ Direct local square-root targets throughout the complete A-18 square-input classification.
default(parisizemax,800000000);
tsv(file)=apply(eval,strsplit(readstr(file)[1]," "));
u=21339984;t=u^2-5;
elt(X,Y,m)=Mod(Mod(1,m)*(X%m+(Y%m)*x),x^2-t);
rs(z,p,e)={
  my(m=p^e,zz=z%m);
  if(zz%p==0,
    if(e==1,return([0]));
    if(zz && valuation(zz,p)%2,return([]));
    error("unexpected singular root"));
  if(kronecker(zz,p)!=1,return([]));
  my(x0=lift(sqrt(Mod(zz,p))),power=p);
  for(i=2,e,x0=(x0+(zz-x0^2)*lift(1/Mod(2*x0,p)))%(power*p);power*=p);
  if((x0^2-zz)%m,error("bad lifted root"));
  [x0,-x0%m];
};
schedule(q,e,kind)={
  my(m=q^e,ambient=(q-kronecker(t,q))*q^(e-1),eta=elt(aa,bb,m),ord=ambient,fac=factor(ambient));
  if(eta^ambient!=1,error("ambient unit order"));
  for(j=1,matsize(fac)[1],
    my(r=fac[j,1]);
    while(ord%r==0 && eta^(ord/r)==1,ord/=r);
  );
  my(h=ord,ff=factor(ord));
  for(j=1,matsize(ff)[1],
    my(r=ff[j,1],kk=valuation(D,r),power=1);
    while(power<=10000001\r,power*=r;kk++);
    h/=r^min(kk,ff[j,2]);
  );
  my(inv=elt(u,-1,m)/5*elt(aa,-bb,m)^(n0%ord),good=List());
  if(kind==1,
    my(roots=rs(5,q,e));
    for(j=1,#roots,my(z=elt(roots[j],q,m));if((z*inv)^h==1,listput(good,z)));
  ,
    my(roots=rs(22,q,e));
    for(j=1,#roots,
      my(X=lift(Mod(2+roots[j],m)/3),Y=rs(lift(Mod(X^2-5,m)/t),q,e));
      for(k=1,#Y,my(z=elt(X,Y[k],m));if((z*inv)^h==1,listput(good,z)));
    );
  );
  [ord,h,Vec(good),eta];
};
check()={
  my(w=tsv("quartic48-seed-A18-square-full-unit.tsv"));aa=w[3];bb=w[4];
  if(w[1]!=u||w[2]!=36606346,error("full positive period"));
  D=readvec("quartic48-seed-nine-index.gp")[2]*309671;
  n0=eval(strsplit(readstr("quartic48-seed-A18-row.tsv")[1]," ")[2]);
  my(old=[19,13499,26171,44171,52571,67931,75731],Q0=(1709^19-1)/1708,R=(Q0+1)/(8*2357*309671));
  my(S0=(t+1)*Q0*prod(j=1,#old,old[j]^2+old[j]+1),S=S0,period=R*20000159*10000079);
  my(z=lift(elt(u,1,27)*elt(aa,bb,27)^(n0%54)),X=lift(polcoef(z,0))%27);
  if((6*X^2-8*X-12)%27!=9 || valuation(S0,3)!=1,error("single factor 3"));
  my(cards=readvec("quartic48-seed-A18-square-cards.gp"),inputs=readvec("quartic48-seed-A18-independent-inputs-100000000.txt"));
  if(#cards!=#inputs||#cards!=76695,error("complete input list"));
  my(count=vector(6),yes=List(),edges=List());
  for(i=1,#cards,
    my(c=cards[i],p=c[1],k=c[2],F=p^2+p+1);
    if(p!=inputs[i]||!isprime(p),error("input coverage"));
    count[k]++;
    if(k==1,if(p%3!=1,error("3 obstruction"));next);
    if(k==2||k==3,
      my(q=c[3]);
      if(!isprime(q)||F%q,error("character output factor"));
      if(k==2,
        if(q==11,
          if(valuation(F,11)<2 && kronecker(t,11)==1,error("11 obstruction")),
          if(kronecker(22,q)==1 && kronecker(-2*t,q)==1,error("ordinary character"))
        ),
        if(kronecker(5,q)!=1||kronecker(22,q)!=1,error("quadratic-descent conditions"));
        my(sq=sqrt(Mod(22,q)),h=sqrt(Mod(5,q)));
        forstep(s=-1,1,2,my(x0=(2+s*sq)/3);if(kronecker(lift((u+h)*(x0+h)),q)!=-1,error("descent output")));
      );
      next;
    );
    if(k==4,
      my(q=c[3],e=c[4]);
      if(!isprime(q)||F%q||e!=valuation(S0*F,q),error("required full multiplicity"));
      my(out=schedule(q,e,2));
      if(#out[3],error("claimed empty output schedule"));
      next;
    );
    if(!isprime(F)||gcd(S0,F)>1,error("survivor output"));
    my(inp=schedule(p,2,1),out=schedule(F,1,2));
    if(!#inp[3]||!#out[3],error("positive standalone schedules"));
    if(k==5,
      my(r=c[3],a=c[4],op=inp[1]/p,etap=elt(aa,bb,p),g=elt(u,-1,p)^2/5);
      if(!isprime(r)||op%r||out[1]%r||etap^(2*op/r)==1,error("shared group order"));
      if(etap^(2*a*op/r)!=g^(op/r),error("unique mandatory residue"));
      my(proj=out[4]^(a*out[1]/r),invseed=elt(u,-1,F)/5);
      for(j=1,#out[3],if((out[3][j]*invseed)^(out[1]/r)==proj,error("compatible overlap")));
      listput(edges,p);next;
    );
    if(k!=6 || gcd(inp[2],out[2])>1||gcd(inp[2]*out[2],period)>1||gcd(S,F)>1,
      error("joint prime periods or Euler outputs"));
    period*=inp[2]*out[2];S*=F;listput(yes,p);
  );
  if(#yes!=21||#edges!=14||yes[1]!=32690699,error("positive or overlap controls"));
  print(["classification",count,"new_complete_squares",Vec(yes),"overlaps_rejected",Vec(edges)]);
  print(["joint_signed_blocks",9+#yes,"minimum",yes[1],"simultaneous_product",S]);
};
check();
