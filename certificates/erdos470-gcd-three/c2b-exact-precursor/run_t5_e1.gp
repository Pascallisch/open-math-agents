read("exact.gp"); EMAX=1;
{ my(t0=getwalltime()); nodes=0; dfs(1,1,10,[],5); print("t=",5," EMAX=",EMAX," nodes=",nodes," sols=",#sols," uncovered=",#unc," ecap=",ecap," ms=",getwalltime()-t0);
  for(i=1,#unc, print("UNC ",unc[i])); }
quit
