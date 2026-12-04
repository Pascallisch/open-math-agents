\\ Use the quadratic order of discriminant 4*d, whose basis is 1,sqrt(d).
checkpell()={
  my(d=4462921);
  if(!isprime(d) || d%132 != 1,error("prime or congruence"));
  my(z=quadunit(4*d),u=component(z,2),v=component(z,3));
  if(u<=0 || v<=0 || u^2-d*v^2 != -1,error("Pell identity"));
  if([u%132,v%132]!=[60,13] || kronecker(-33,(u+v)%132)!=-1,error("character"));
  print("Pell ",[u%132,v%132]," norm ",u^2-d*v^2," character ",kronecker(-33,(u+v)%132));
}
checkpell();
