\\ Validation: choose (A,B) with A V0 - B sigma(V0) = 1 for known V0, check the search recovers V0.
read("exact.gp");
test(V0,T)={ my(s=sigma(V0),g=gcd(V0,s),u,v,AB);
  if(g!=1, print("skip ",V0); return);
  AB=gcdext(V0,-s); \\ u*V0 + v*(-s) = 1
  A=AB[1]; B=AB[2];
  while(A<=0||B<=0, A+=s; B+=V0);
  nodes=0; sols=List(); unc=List(); ecap=0;
  dfs(1,1,10,[],T);
  print("V0=",V0," ",factor(V0)~," A=",A," B=",B," found=",#[x|x<-Vec(sols),x[1]==V0]," allsols=",apply(x->x[1],Vec(sols)));
}
test(17*101*853,3); test(23*29^2,2); test(19*37^3,2); test(17*19^2*43,3); test(41^2*43^2,2); test(29*31,2); test(19*23*29*31,4); test(23^3*41,2); test(17*101*853*1201,4);
