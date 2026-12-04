\\ Run gp -fq check_plants.gp in this directory.
B=9*313*17047^4*2159636974787^2;
S=13*314*(17047^5-1)/(17047-1)*(2159636974787^2+2159636974787+1);
small=298865050741979;
checkplant(p,card)={my(F=(p^313-1)/(p-1),q=if(p==101,F/small,F));
  if(card[1][1]!=q || !primecertisvalid(card),error("large prime certificate"));
  my(factors=if(p==101,[small,q],[q]),A=B*p^312,sa=S*F);
  if(!isprime(small) || prod(i=1,#factors,factors[i])!=F,error("factorization"));
  my(test=vector(#factors,i,my(l=factors[i]);lift((Mod(4,l)/B)^((l-1)/gcd(l-1,312)))==1));
  if(test!=if(p==101,[1,1],[0]) || gcd(A,sa)!=1 || sa>=2*A-8,error("plant control"));
  print([p,#digits(A),vector(#factors,i,#digits(factors[i])),#card,test]);};
checkplant(101,read("certificate101.json"));
checkplant(103,read("certificate103.json"));
if(lift((Mod(-8,79)/S)^39)!=78,error("79"));
