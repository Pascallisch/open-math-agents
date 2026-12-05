\\ Complete list for 3003^2 < t <= 10^7 with every Phi_3(t) prime factor split.
pool()={
  my(f,out,bad);
  forprime(t=3003^2+1,10^7,
    if(t%3!=2,next);
    f=factor(t^2+t+1);
    bad=0;
    for(j=1,matsize(f)[1],if(kronecker(182,f[j,1])!=1,bad=f[j,1];break));
    if(bad,print([t,bad]);next);
    out=vector(matsize(f)[1],j,[f[j,1],f[j,2]]);
    print([t,out]);
  );
};
pool();
