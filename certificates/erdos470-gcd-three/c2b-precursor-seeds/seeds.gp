read("exact_gen.gp");
seedrun(c,T,E)={ my(G=gcd(2*c,sigma(c))); C=c; A=2*c/G; B=sigma(c)/G; EMAX=E; sols=List(); unc=List(); ecap=0;
  print("seed ",c," = ",factor(c)~," G=",G," eq: ",A,"V - ",B,"sigma(V) = 1   I(c)=",sigma(c)/c*1.);
  if(A<=B, print("  A<=B: no deficient precursor"); return);
  for(t=1,T, nodes=0; my(t0=getwalltime()); dfs(1,1,2,[],t); print("  t=",t," EMAX=",E," nodes=",nodes," sols=",#sols," unc=",#unc," ms=",getwalltime()-t0)); }
