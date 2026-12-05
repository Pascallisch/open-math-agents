\\ Pair step: if D(X) = 2X - sigma(X) = D and p<q are fresh primes with
\\   (D p - S)(D q - S) = S^2 + S D + D^2,   S = sigma(X),
\\ then D(X p q) = D.  Enumerate successors of known exact precursors, a few levels deep.
Dd(x)=2*x-sigma(x);
succ(X)={ my(D=Dd(X),S=sigma(X),N=S^2+S*D+D^2,out=List(),g,p,q);
  fordiv(N,f, if(f^2>=N,break); if((f+S)%D,next); g=N/f; if((g+S)%D,next);
    p=(f+S)/D; q=(g+S)/D;
    if(p<=2||q<=p||X%p==0||X%q==0||!isprime(p)||!isprime(q),next);
    if(Dd(X*p*q)!=D,error("pair step"));
    listput(out,[p,q])); Vec(out); }
walk(X0,depth,maxdig)={ my(level=[X0]);
  for(k=1,depth, my(nxt=List());
    foreach(level,X, if(#digits(sigma(X)^2)>maxdig, print("  stop: ",X," modulus too large"); next);
      my(sc=succ(X)); print("  level ",k-1," X=",X," D=",Dd(X)," omega=",omega(X)," successors (p,q): ",sc);
      foreach(sc,pq, listput(nxt,X*pq[1]*pq[2])));
    level=Vec(nxt); if(!#level,break)); }
print("seed 105 lane, D=6:"); walk(1155,4,70);
print("seed 1365 lane, D=42:"); walk(1365*67*1451,3,70); walk(1365*83*283,3,70);
quit
