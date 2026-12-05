\\ Read from this directory. Rebuild all core divisor sums using PARI.
CASES=[];
T=readstr("accepted.tsv");
read("signed-inversion.gp");
{
  for(i=1,#T,
    my(v=apply(eval, strsplit(T[i]," ")),a=v[1]*v[2]^2);
    solve_case([2*a,sigma(a),2*a,-2,-2,2,0,2]);
    if(#HITS,error("full excess-two candidate: ",v)));
  for(i=1,3,
    my(row=[[451,3,2,5,2],[4589,3,4,5,2],[2585,3,2,29,2]][i],
       a=row[1],p=row[2],e=row[3],q=row[4],f=row[5],
       n=a*p^e*q^f,target=2*n-sigma(n));
    solve_case([2*a,sigma(a),2*a,target,target,2,0,2]);
    if(!setsearch(Set(Vec(HITS)),[target,[[p,e],[q,f]]]),error("lost control ",row)));
  print("verified ",#T," two-base searches and three positive controls");
}
