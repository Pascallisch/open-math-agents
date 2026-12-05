\\ Emit a checkable obstruction at 3 and at 5, or zero when both quadratic tests pass.
default(factor_proven,1);
edgew(p,m)={
  my(h=(p^m-1)/(p-1),d=gcd(22022,h),f);
  if(d>1,return(d));
  if(kronecker(182,h)!=1,return(h));
  f=factor(h);
  for(j=1,matsize(f)[1],if(kronecker(182,f[j,1])!=1,return(f[j,1])));
  return(0);
};
edge(lo,hi)={forprime(p=lo,hi,print(p,",",edgew(p,3),",",edgew(p,5)))};
edge(9018010,9018009+260000);
edge(18034354-260000,18034354);
