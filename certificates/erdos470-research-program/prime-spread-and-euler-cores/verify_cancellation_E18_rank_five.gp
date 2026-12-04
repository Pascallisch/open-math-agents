\\ Separate prime enumeration and exact rational exponent-box replay at E=18.
back(P,E,F)={
  my(low=1,high=1,k=0,priority=0,n=#P);
  for(i=1,n,
    my(p=P[i],z=p^E[i],r=(p*z-1)/(z*(p-1)));
    low*=r;high*=if(F[i],r,p/(p-1));
    if(!F[i] && (!k || z<priority),k=i;priority=z);
  );
  if(low>=2,return(0));
  if(high<2,return(high));
  if(!k,error("unclassified deficient background"));
  my(G=F,V=E);G[k]=1;V[k]+=2;
  max(back(P,E,G),back(P,V,F));
};
box(P,E,F,special,rad)={
  my(low=1,high=1,k=0,priority=0,n=1);
  nodes++;
  for(i=1,5,
    my(p=P[i],z=p^E[i],r=(p*z-1)/(z*(p-1)));
    low*=r;high*=if(F[i],r,p/(p-1));n*=z;
    if(!F[i] && (!k || z<priority),k=i;priority=z);
  );
  if(low>=2 || high<2-24/max(n,4001),return());
  if(!k,
    if(n>=4001 && n*low==2*n-24,listput(hits,[P,E,n]));
    return();
  );
  my(G=F,V=E,part=(P[k]^(E[k]+1)-1)/(P[k]-1));
  G[k]=1;V[k]+=if(k==special,4,2);
  if(gcd(3*rad,part)<=3,box(P,E,G,special,rad));
  box(P,V,F,special,rad);
};
support(P)={
  if(prod(i=1,5,P[i]/(P[i]-1))<cut,return());
  supports++;
  my(rad=prod(i=1,5,P[i]));
  for(k=1,5,if(P[k]%4==1,
    assignments++;
    if(gcd(P[k]+1,3*rad)<=3,
      box(P,vector(5,j,if(j==k,1,2)),vector(5),k,rad));
  ));
};
run()={
  my(P=[3,7,13,19],h=back(P,[2,2,2,2],[0,0,0,0]));
  my(qmax=floor((2+24/prod(i=1,4,P[i])^2)/(2-h)));
  if(h!=488061/244036 || qmax!=44370,error("unbounded prefix"));
  cut=2-24/(3^2*7^2*13^2*19^2*23);
  if(2093/1056*200/199>=cut,error("tail outside exceptional support"));
  supports=0;assignments=0;nodes=0;hits=List();
  my(pr=select(p->p!=17,primes([13,200])));
  for(i=1,#pr,for(j=i+1,#pr,for(k=j+1,#pr,support([3,7,pr[i],pr[j],pr[k]]))));
  forprime(p=201,qmax,support([3,7,13,19,p]));
  if(supports!=4637 || assignments!=6947 || #hits,error("finite support or exact deficiency"));
  print(["background",h,"max fresh prime",qmax,"supports",supports,"Euler assignments",assignments,"exponent boxes",nodes,"solutions",Vec(hits)]);
};
run();
