default(parisizemax,1000000000);
run(t) = {
  my(K=bnfinit(x^2-t,1),a,b,sol,unit,reps);
  if(!bnfcertify(K),error("quadratic field certification"));
  unit=lift(K.fu[1]);a=abs(polcoef(unit,0));b=abs(polcoef(unit,1));
  if(a*a-t*b*b!=1,error("unit norm"));
  sol=bnfisintnorm(K,5);
  reps=vector(#sol,i,[polcoef(sol[i],0),polcoef(sol[i],1)]);
  for(i=1,#reps,if(reps[i][1]^2-t*reps[i][2]^2!=5,error("seed norm")));
  print([t,a,b,reps]);
};
forprimestep(t=91,20000,120,if((t+1)%121 && !#select(l->l!=2 && l!=11 && kronecker(22,l)!=1, factor(t+1)[,1]),run(t)));
