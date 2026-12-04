\\ Direct residue group and differential census for the exact exponent 312.
F(x) = if(x==1,313+0*x,(x^313-1)/(x-1));
D(x) = if(x==1,156+0*x,313*x^313/(x^313-1)-x/(x-1));
main()={
  my(B=9*313*17047^4*2159636974787^2,S=13*314*(17047^5-1)/(17047-1)*(2159636974787^2+2159636974787+1));
  my(q=313,h=312,bound=100000,ct=0,nfull=0,exc=List(),nontrivial=List(),maxk=0);
  forprime(l=5,bound,
    if(h%l==0,next);
    my(n=l-1,g=znprimroot(l),y=F(g),m=n/gcd(h,n),v=znorder(y^m),D0=D(g),ranktwo=0);
    my(x=Mod(1,l),yk=Mod(1,l),k=0);
    for(j=0,n-1,
      k=j;my(z=F(x));
      if(z!=0,
        if(v<n,v=lcm(v,znorder(z/yk)));
        if(!ranktwo && D(x)!=D0,ranktwo=1);
      );
      if(v==n && ranktwo,break);
      x*=g;yk*=y;
    );
    maxk=max(maxk,k);ct++;
    if(v==n && ranktwo,nfull++);
    my(wit=-1,t=Mod(1,l),sl=Mod(S,l));
    for(j=0,m-1,
      my(value=Mod(B,l)*t^h,target=2*value-8);
      if(value!=7 && value!=-1 && if(sl==0,target==0,target!=0 && (target/sl/y^j)^v==1),wit=j;break);
      t*=g;
    );
    if(wit<0 || !ranktwo,error("local obstruction at ",l));
    if(wit>0,listput(nontrivial,[l,wit]));
    if(v!=n || !ranktwo,listput(exc,[l,lift(g),m,v,ranktwo,wit]));
  );
  print(["bound",bound,"regular primes",ct,"full residual group and tangent",nfull,"singular primes",[2,3,13],"max scanned index",maxk]);
  print(["exceptions with witness [prime, primitive root, input subgroup size, vertical size, differential rank two, exponent]",Vec(exc)]);
  print(["all regular prime targets admitted with both terminal residues nonzero; nonzero input witnesses",Vec(nontrivial)]);
};
main();
