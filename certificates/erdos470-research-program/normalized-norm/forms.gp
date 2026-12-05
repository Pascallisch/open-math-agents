principal(D) = {my(b=D%2);Qfb(1,b,(b^2-D)/4)};
kernel(n) = core(n);
idealcheck(A,B)={
  my(u=kernel(A),v=kernel(B),w=u*v,M=A+B,D=if(w%4==3,-w,-4*w));
  my(C=principal(D),T=M,branch=1,P,actual);
  forprime(p=2,u,if(u%p==0,C=qfbcomp(C,qfbprimeform(D,p))));
  if(M%2==0,if(w%4==1,T=M/2;branch=2;C=qfbcomp(C,qfbprimeform(D,2)),
                       T=M/4;branch=3));
  C=qfbred(C); actual=(C!=principal(D));
  if(actual!=if(branch==2,w>1,u>1&&v>1),error("principal class criterion"));
  my(options=[principal(D)],f=factor(T),a,h,hs,tmp);
  for(i=1,matsize(f)[1],
    if(kronecker(D,f[i,1])!=1,error("inert or ramified output"));
    h=qfbpow(qfbprimeform(D,f[i,1]),f[i,2]);hs=qfbpow(h,-1);
    tmp=vector(2*#options,j,qfbred(qfbcomp(options[(j+1)\2],if(j%2,h,hs))));
    options=Set(tmp));
  if(!setsearch(options,C),error("target absent"));
  return(branch)
};
cnt=[0,0,0];
for(A=1,100,for(B=1,100,if(gcd(A,B)==1,cnt[idealcheck(A,B)]++)));
print("Coprime ordered inputs through 100 in the three dyadic cases: ",cnt);
