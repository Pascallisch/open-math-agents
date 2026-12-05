\\ Exhaustive search by omega(V)=t for odd V coprime to 906465 with 8633 V - 8064 sigma(V) = 1.
\\ Blocks in increasing prime order; largest-prime block forced:
\\   p = floor(Y/d)+1, (Y mod d)*sigma(p^(a-1)) = d-1, Y = B sigma(U), d = A U - Y.
\\ Pair of singletons (p<q) solved by (dp-Y)(dq-Y) = Y^2+dY+d.
A=8633; B=8064; EMAX=6; LOOPMAX=2*10^9;
nodes=0; sols=List(); unc=List(); ecap=0;
bad(p)=(p==3||p==5||p==7||p==89||p==97||p%2==0);
lastblock(U,sU,last,fac,needhi)={
  my(Y=B*sU,d=A*U-Y,p,r,S,a,s);
  if(d<=0,return);
  p=Y\d+1; r=Y%d;
  if(p<=last||bad(p),return);
  if(d==1, if(needhi||!ispseudoprime(p),return); listput(sols,[U*p,concat(fac,[[p,1]])]); print("SOLUTION ",U*p," ",concat(fac,[[p,1]]),"  (d=1: p = A U, never prime; kept as a check)"); return);
  if(r==0||(d-1)%r,return);
  S=(d-1)/r; if(needhi&&S==1,return);
  if(!ispseudoprime(p),return);
  a=1; s=1; while(s<S, s=s*p+1; a++);
  if(s!=S,return);
  if(A*U*p^a-B*sU*sigma(p^a)!=1, error("identity"));
  listput(sols,[U*p^a,concat(fac,[[p,a]])]); print("SOLUTION ",U*p^a," ",concat(fac,[[p,a]]));
}
lasttwo(U,sU,last,fac)={
  my(Y=B*sU,d=A*U-Y,N,p,q,g);
  if(d<=0,return);
  N=Y^2+d*Y+d;
  fordiv(N,f, if(f^2>=N,break); if((f+Y)%d,next); g=N/f; if((g+Y)%d,next);
    p=(f+Y)/d; q=(g+Y)/d;
    if(p<=last||q<=p||bad(p)||bad(q),next);
    if(ispseudoprime(p)&&ispseudoprime(q),
      if(A*U*p*q-B*sU*(p+1)*(q+1)!=1,error("pair"));
      listput(sols,[U*p*q,concat(fac,[[p,1],[q,1]])]); print("SOLUTION ",U*p*q," ",concat(fac,[[p,1],[q,1]]))));
}
dfs(U,sU,last,fac,k)={
  my(m,d,pb,pe,s,e);
  nodes++;
  if(k==1, lastblock(U,sU,last,fac,0); return);
  if(k==2, lasttwo(U,sU,last,fac));
  m=last+2; d=A*U-B*sU; if(m*d-1<=0,return);
  pb=1+(k*(A*U*m-1))\(m*d-1);
  if(pb>LOOPMAX, listput(unc,[k,U,fac,pb]); pb=LOOPMAX);
  forprime(p=max(last+1,(B*sU)\(A*U-B*sU)+1),pb,  \\ p > Y/d is forced by d(Up) = p d - Y > 0
   
    if(bad(p),next);
    if(B*sU*(p+1)>=A*U*p,next);
    pe=1;
    for(e=1,EMAX+1,
      pe*=p; s=sU*((pe*p-1)/(p-1));
      if(B*s>=A*U*pe,break);
      if(e==EMAX+1, ecap++; break);
      if(k==2&&e==1, lastblock(U*pe,s,p,concat(fac,[[p,e]]),1),
        dfs(U*pe,s,p,concat(fac,[[p,e]]),k-1))));
}
run(T)={ for(t=1,T, dfs(1,1,10,[],t); print("t=",t," nodes=",nodes," sols=",#sols," uncovered=",#unc," ecap=",ecap)); }
