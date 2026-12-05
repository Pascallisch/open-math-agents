\\ Direct factorization in maximal orders of imaginary quadratic fields.
verify(u,v)={
  my(d=u*v,b=bnfinit(x^2+d),FF=matid(2),fac=factor(u),P,Q,cc,expectprincipal,term,ii,alpha,A,B,M,T,type,cl,all,pr,p,J);
  if(!bnfcertify(b),error("uncertified class group"));
  for(i=1,matsize(fac)[1],P=idealprimedec(b,fac[i,1])[1];if(P.e!=2,error("unramified coefficient"));FF=idealmul(b,FF,P));
  for(z=1,6,for(s=1,6,
    A=u*z^2;B=v*s^2;if(gcd(A,B)>1,next);
    M=A+B;T=M;type=1;term=FF;alpha=Mod(u*z+s*x,x^2+d);
    if(M%2==0,if(d%4==1,
      type=2;T=M/2;P=idealprimedec(b,2)[1];term=idealmul(b,FF,P),
      type=3;T=M/4;alpha=alpha/2));
    expectprincipal=if(type==2,d==1,u==1||v==1);cl=bnfisprincipal(b,term,0);
    if((vecsum(Vec(cl))==0)!=expectprincipal,error("principal class test"));
    J=matid(2);all=idealfactor(b,alpha);
    for(j=1,matsize(all)[1],
      pr=all[j,1];p=pr.p;
      if(u%p==0 || (type==2&&p==2),if(pr.e!=2||all[j,2]!=1,error("bad forced factor"));next);
      if(pr.e!=1||pr.f!=1||all[j,2]!=valuation(T,p),error("bad split valuation"));
      J=idealmul(b,J,idealpow(b,pr,all[j,2])));
    if(idealnorm(b,J)!=T||bnfisprincipal(b,J,0)!=cl,error("class or norm mismatch"));
    cases[type]++;if(!expectprincipal,nontrivial[type]++)));
};
cases=vector(3);nontrivial=vector(3);for(u=1,13,if(issquarefree(u),for(v=1,13,if(issquarefree(v)&&gcd(u,v)==1,verify(u,v)))));print("cases ",cases," nonprincipal ",nontrivial);
