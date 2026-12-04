default(parisizemax,1500000000);
kernel_search(B)={
  my(st=vector(8), MX=0, OX=0, sigmas=0);
  forstep(K=25,B,24,
    if(K%5==0 || !issquarefree(K),next);
    my(fa=factor(K));if(matsize(fa)[1]>2,next);
    st[1]++;
    my(D=-20*K,one=Qfb(1,0,5*K),P=qfbred(Qfb(3,2,(5*K+1)/3)), A=qfbred(Qfb(2*K,2*K,(K+5)/2)));
    if(A==one || qfbpow(A,2)!=one || qfbcomp(P,A)==one,error("ramified classes"));
    my(h=qfbclassno(D));if(qfbpow(P,h)!=one,error("computational class exponent"));
    my(o=h, ff=factor(h));
    for(i=1,matsize(ff)[1],
      my(p=ff[i,1]);if(!isprime(p),error("uncertified factor"));
      while(o%p==0 && qfbpow(P,o/p)==one,o/=p);
    );
    if(qfbpow(P,o)!=one,error("bad order"));
    if(o%2,next);st[2]++;my(l=o/2);
    if(l<3 || !isprime(l),next);st[3]++;
    if(qfbpow(P,l)!=A,next);st[4]++;
    if(l>MX,MX=l;OX=K);
    if(Mod(2,K)*Mod(3,K)^l!=Mod(5,K),next);st[5]++;
    my(t=2*3^l-5);if(t%K,error("modular test"));
    my(x=sqrtint(t/K));if(K*x*x!=t,next);st[6]++;
    my(r=(3^l-1)/2,target=8*3^(l-1)-4,sh=sigma(t));
    print("GEOMETRIC ",[K,l,x,t,sh,target,isprime(r)]);
    if(isprime(r),st[7]++);
    if(sh==target,st[8]++;print("SIGMA ALERT ",[K,l,x,t,r,sh,isprime(r)]););
  );
  print("RESULT ",[B,st,MX,OX]);
};
