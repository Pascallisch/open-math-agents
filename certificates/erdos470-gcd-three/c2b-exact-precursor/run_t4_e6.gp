read("exact.gp"); EMAX=6;
{ my(t0=getwalltime()); nodes=0; dfs(1,1,10,[],4); print("t=",4," EMAX=",EMAX," nodes=",nodes," sols=",#sols," uncovered=",#unc," ecap=",ecap," ms=",getwalltime()-t0);
  for(i=1,#unc, print("UNC ",unc[i])); }
quit
