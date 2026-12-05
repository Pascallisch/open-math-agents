read("exact_gen.gp");
\\ Census: odd deficient seeds c < 20000 with 3|c, 5|c, 7|c (the 105-family shape) and index > 1.8;
\\ count those with an exact precursor V (D(cV) = gcd(2c,sigma(c))) of rank <= 2, exponents <= 6.
{ my(tot=0,hit=0,hits=List());
  forstep(c=105,20000,210, my(sc=sigma(c)); if(2*c<=sc || sc<1.8*c, next);
    my(G=gcd(2*c,sc)); C=c; A=2*c/G; B=sc/G; EMAX=6; sols=List(); unc=List();
    for(t=1,2, dfs(1,1,2,[],t));
    tot++; if(#sols, hit++; listput(hits,[c,G,apply(x->x[1],Vec(sols))])));
  print("seeds tested ",tot,"; with an exact precursor of rank <= 2: ",hit);
  foreach(hits,h,print("  ",h)); }
quit
