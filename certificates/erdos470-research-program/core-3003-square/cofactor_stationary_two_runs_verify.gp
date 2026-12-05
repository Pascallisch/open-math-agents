\\ INPUT is a vector of four-tuples of zero-based start, length, start, length.
\\ Check the full products, complete Phi_3 classifications, and exact rational sums.
default(factor_proven,1);
VV=9018009; YY=18034354; XX=22022; KK=22021;
PS=primes([VV+1,YY]); CUBEMAP=Map();
eligible(p)={
  my(ans,h=p^2+p+1,f);
  if(mapisdefined(CUBEMAP,p,&ans),return(ans));
  ans=1;
  if(gcd(XX,h)>1 || kronecker(182,h)!=1 || p%3==1,ans=0,
    f=factor(h);
    for(t=1,matsize(f)[1],if(kronecker(182,f[t,1])!=1,ans=0;break)));
  mapput(CUBEMAP,p,ans); ans;
};
extremes(v)={
  my(n=#v,s=vector(n+1),t=vector(n+1));
  for(k=1,n,s[k+1]=s[k]+1/v[n+1-k]^3;t[k+1]=t[k]+1/v[k]^3);
  [s,t];
};
classify(z)={
  my(i=z[1],a=z[2],j=z[3],b=z[4],u,v,q,l);
  if(#z==4,u=PS[i+1..i+a];v=PS[j+1..j+b];q=concat(u,v),
    \\ Internal-hole rows encode [start, rank, h, the h missing offsets].
    l=select(x->!setsearch(Set(z[4..#z]),x),[0..a+j-1]);
    q=vector(#l,t,PS[i+l[t]+1]);u=q[1..a\2];v=q[a\2+1..a]);
  my(n=#q,r=prod(t=1,n,q[t]),f=prod(t=1,n,q[t]-1),h=KK*r-XX*f);
  my(d,ss,bb,e,one,other,left,right,lo,hi,ans=List());
  if(h<=0 || KK*prod(t=1,n,q[t]^2+q[t]+1)>=XX*r^2,return(0));
  ss=1;bb=1;
  for(t=1,n,e=if(eligible(q[t]),2,4); ss*=(q[t]^(e+1)-1)/(q[t]-1);bb*=q[t]^e);
  if(KK*ss>=XX*bb,return(1));
  one=select(eligible,u); other=select(eligible,v);
  left=extremes(one);right=extremes(other);
  d=h/(KK*r);lo=d-n/VV^5;hi=d+n*(n-1)/(2*VV^6)+1/(KK*VV^6);
  for(x=1,#one+1,for(y=1,#other+1,
    if(left[1][x]+right[1][y]<=hi && left[2][x]+right[2][y]>=lo,
      listput(ans,[x-1,y-1]))));
  if(#ans,print("unresolved ",z," ",Vec(ans));return(3));
  return(2);
};
verify()={
  my(ct=vector(4),r);
  for(t=1,#INPUT,r=classify(INPUT[t]);ct[r+1]++;if(r>0,print("square ",INPUT[t]," ",r)));
  print("totals ",ct," distinct cubic classifications ",#CUBEMAP);
};
verify();
