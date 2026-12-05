read("exact.gp"); EMAX=12;
{ for(t=1,2, my(t0=getwalltime()); nodes=0; dfs(1,1,10,[],t); print("t=",t," EMAX=",EMAX," nodes=",nodes," sols=",#sols," uncovered=",#unc," ecap=",ecap," ms=",getwalltime()-t0)); }
quit
