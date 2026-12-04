\\ PARI/GP 2.17.2. All rank bounds below use algebraic descent.
check() = {
  my(base = ellinit([0,-1,1,0,0]), bounds=ellrank(base), torsion=elltors(base));
  if(bounds[2] != 0 || torsion[1] != 5, error("11.a3 group"));
  my(points = vector(5, i, ellmul(base, torsion[3][1], i)));
  if(Set(points) != Set([[0],[0,0],[0,-1],[1,0],[1,-1]]), error("11.a3 points"));
  print("11.a3 ", bounds[1..2], " ", points);
  my(others = List());
  forstep(r=1,513,8,
    my(c = ellinit([0,2,0,4*(1-2*r),8]), rb = ellrank(c));
    if(rb[2] == 0,
      if(r != 1 && elltors(c)[1] != 1, error("unexpected torsion"));
      listput(others,r)
    )
  );
  my(target = [1,41,57,65,113,265,281,297,321,345,353,377,409,465]);
  if(Vec(others) != target, error("rank-zero set"));
  print("rank zero ",Vec(others));
  forstep(b=6,12,6,
    my(h = 3^13*5^b, sh = sigma(h));
    print("core ", b," ", apply(x->factor(x),[2*h+22,2*h+22-sh,22,sh-22]))
  );
  for(i=1,4,
    my(p=[503,1719611,4462921,9085019][i]);
    my(u=lift(Mod(p,132*(p-1))^p), g=((u-1)/(p-1))%132);
    print("present-order factor ",p," ",g," ",kronecker(-33,g))
  );
  my(p=1719611,q=288894649);
  if(!isprime(p) || !isprime(q) || znorder(Mod(p,q)) != p || kronecker(-33,q) != -1, error("inert divisor"));
  print("inert divisor ",q," order ",p);
}
check();
