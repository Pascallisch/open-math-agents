\\ Exact control: limit v<=100000; first four positive odd solutions before coprimality.
check(ok,label)=if(!ok,error(label));
receipt(bound=100000)={
  my(pairs=0,admissible=0,tried=0,inspected=0,hits=List(),skips=List(),best=0,bestrow=[]);
  my(sumA=0,overlaps=0,first=[],last=[]);
  forprime(u=3,bound-2,
    my(v=u+2);if(!isprime(v),next);pairs++;
    my(n=(u*v)^2,F=u^2+u+1,G=v^2+v+1,T=F*G);
    check(gcd(F,G)==if(u%7==2,7,1),"twin cyclotomic resultant");
    overlaps+=(gcd(F,G)==7);
    if(gcd(n,T)>1,next);admissible++;
    my(a0=lift(-1/Mod(n,T)));if(a0%2==0,a0+=T);
    check(a0>0 && a0<=2*T && a0%2==1 && (2*a0*n+2)%T==0,"initial odd residue");
    for(j=0,3,
      my(A=a0+2*j*T);tried++;
      if(gcd(A,u*v)>1,listput(skips,[u,v,j+1,gcd(A,u*v)]);next);
      inspected++;sumA+=A;my(Z=2*A*n+2,Y=sigma(A)*T,gap=Y-Z);
      check(Z%T==0 && gcd(A,n)==1 && A%2==1,"inspected coprime row");
      if(!#first,first=[u,v,A,gap]);last=[u,v,A,gap];
      if(gap==0,listput(hits,[u,v,j+1,A]));
      if(!best || abs(gap)<best,best=abs(gap);bestrow=[u,v,j+1,A,gap])
    )
  );
  print("largest allowed v = ",bound,"; odd twin pairs = ",pairs,"; gcd(n,T)=1 = ",admissible);
  print("odd A candidates = ",tried,"; noncoprime = ",#skips,"; inspected coprime A = ",inspected,"; exact hits = ",#hits);
  print("hits = ",Vec(hits),"; sum of inspected A = ",sumA);
  print("noncoprime [u,v,odd candidate number,gcd] = ",Vec(skips));
  print("pairs with gcd(Phi3(u),Phi3(v))=7 = ",overlaps);
  print("first [u,v,A,signed gap] = ",first,"; last = ",last);
  print("smallest absolute gap, [u,v,odd candidate number,A,signed gap] = ",best," ",bestrow);
};
receipt();
