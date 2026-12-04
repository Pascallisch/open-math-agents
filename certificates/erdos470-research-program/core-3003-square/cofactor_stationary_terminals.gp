\\ Run in this directory with the accompanying certificate data.
default(parisizemax,800000000);
anchors=[9028609,9513071,9557113,9953491,10217743,10746247,10834331,10966457,11010499,11494961,12067507,12596011,3957834329];
M=lcm(22021,lcm(vector(43,i,i)));
Z=1579*M-1;
W=[11011,11011*Z^2,11011*prod(i=1,#anchors,anchors[i]^2)];
P=apply(w->2*w+15,W);
Q=vector(#W,i,(P[i]*(2*W[i]-11011)-15)/16);
expected=concat(concat(anchors,[Z]),concat(P,Q));
cards=readvec("cofactor-stationary-terminal-primecards.gp.dat");
if(#cards!=#expected,error("incomplete receipt"));
check(i)={
  my(n=expected[i],c=cards[i][2]);
  if(cards[i][1]!=n || !primecertisvalid(c),error("invalid prime certificate"));
  if(type(c)=="t_INT",if(c!=n,error("wrong prime")),if(c[1][1]!=n,error("wrong ECPP root")));
};
for(i=1,#cards,check(i));
print([#cards,vector(#W,i,[logint(P[i],10)+1,logint(Q[i],10)+1]),apply(t->if(type(t[2])=="t_INT",0,#t[2]),cards)]);
