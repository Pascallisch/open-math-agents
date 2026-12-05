w=3^9*5^4*17^2*311^2*811^2;
if(!isprime(w-2) || !isprime(w+2),error("expected two prime neighbors"));
d=2*w-sigma(w);
if(d!=28078841722938,error("deficiency mismatch"));
print("Team Existence control W=",w,"; deficiency=",d,"; proven-prime neighbors=",w-2,",",w+2);
quit;
