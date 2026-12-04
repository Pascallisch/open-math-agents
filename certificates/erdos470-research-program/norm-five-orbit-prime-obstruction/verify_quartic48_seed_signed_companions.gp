\\ Independently reconstruct the accepted signed companions in prime fields and split rings.
default(parisizemax,500000000);
tsv(file)=apply(eval,strsplit(readstr(file)[1]," "));
sqrtpp(v,p)={my(z=lift(sqrt(Mod(v,p))));Mod(z+(v-z^2)*lift(1/Mod(2*z,p)),p^2)};
check()={
  my(ps=readvec("quartic48-seed-companion-primes.gp")[1],n=0);
  my(indices=readstr("quartic48-seed-nine-moved-roster.tsv"));
  for(j=1,#indices,my(row=strsplit(indices[j]," "));if(row[1]=="A-18",n=eval(row[2])));
  if(!n,error("A-18 integer"));
  my(w=tsv("quartic48-seed-companions-full-unit.tsv"),u=w[1],t=u^2-5,a=w[3],b=w[4]);
  if(w[2]!=36606346,error("full positive unit"));
  my(D=readvec("quartic48-seed-nine-index.gp")[2]*309671);
  my(Q=(1709^19-1)/1708,R=(Q+1)/(8*2357*309671),old=[19,13499,26171,44171,52571,67931,75731]);
  my(S=(t+1)*Q*prod(j=1,#old,old[j]^2+old[j]+1));
  my(used=Set([R,20000159,10000079]),accepted=List(),rejected=List());
  for(k=1,#ps,
    my(p=ps[k],r=(p-1)/2,q=p^2+p+1,s=(q+1)/2,pp=p*p);
    if(!isprime(p)||!isprime(r)||!isprime(q)||!isprime(s),error("primality"));
    if(kronecker(t,p)!=1 || kronecker(t,q)!=-1 || kronecker(22,q)!=1,error("characters"));
    if(vecmin([p,r,s])<=10000001 || gcd(D,p*r*s)>1,error("overlap with original period"));
    my(tau=sqrtpp(t,p),unit=Mod(a,pp)+b*tau,point=(u+tau)*unit^(n%(2*p*r)));
    if(unit^(2*p*r)!=1 || unit^(2*p)==1 || unit^(2*r)==1,error("split ring order"));
    my(five=sqrtpp(5,p),in_count=0);
    forstep(sign=-1,1,2,if(((sign*five+p*tau)/point)^(p*r)==1,in_count++));
    if(in_count!=1,error("exact input phase"));
    my(i=ffgen(Mod(1,q)*(x^2-t),'w),eta=(a%q)+(b%q)*i);
    if(eta^(2*s)!=1 || eta^2==1,error("extension-field order"));
    point=(u+i)*eta^(n%(2*s));
    my(sq=sqrt(Mod(22,q)),matches=0);
    forstep(j=-1,1,2,
      my(X=(2+j*sq)/3,Y=sqrt((X^2-5)/t));
      forstep(h=-1,1,2,
        my(z=lift(X)+lift(h*Y)*i);
        if((z/point)^s==1,matches++);
      );
    );
    if(!matches,listput(rejected,p);next);
    if(#setintersect(used,Set([p,r,s])) || gcd(S,q)>1,error("joint CRT or signed product"));
    used=setunion(used,Set([p,r,s]));
    S*=q;
    listput(accepted,[p,matches]);
  );
  print(["signed_blocks",9+#accepted,"accepted",Vec(accepted),"rejected",Vec(rejected),"product",S]);
};
check();
