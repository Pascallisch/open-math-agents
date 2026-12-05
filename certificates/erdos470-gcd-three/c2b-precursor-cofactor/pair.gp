\\ V = m p q with p<q singleton primes above P(m): (dp-Y)(dq-Y) = Y^2+dY+d, Y=B sigma(m), d=A m - Y.
\\ Covers every odd admissible cofactor m in [M0,M1] (any omega, any exponents in m).
A=8633; B=8064; badset=[3,5,7,89,97];
isbad(p)=(p%2==0||setsearch(Set(badset),p));
pairrun(M0,M1)={
  my(cnt=0,sols=List(),Y,d,N,p,q,g,P,f2,ds,t0=getwalltime());
  forstep(m=M0,M1,2,
    if(sum(j=1,#badset,m%badset[j]==0),next);
    Y=B*sigma(m); d=A*m-Y; if(d<=0,next);
    cnt++;
    P=if(m==1,1,vecmax(factor(m)[,1]));
    N=Y^2+d*Y+d;
    ds=divisors(N);
    for(i=1,#ds, f2=ds[i]; if(f2^2>=N,break);
      if((f2+Y)%d,next); g=N/f2; if((g+Y)%d,next);
      p=(f2+Y)/d; q=(g+Y)/d;
      if(p<=P||q<=p||isbad(p)||isbad(q),next);
      if(ispseudoprime(p)&&ispseudoprime(q)&&m%p&&m%q,
        if(A*m*p*q-B*sigma(m)*(p+1)*(q+1)!=1,error("pair"));
        listput(sols,[m,p,q]); print("SOLUTION ",m," ",p," ",q))));
  print("range ",M0,"..",M1," cofactors with d>0: ",cnt," solutions: ",#sols," ms=",getwalltime()-t0);
}
