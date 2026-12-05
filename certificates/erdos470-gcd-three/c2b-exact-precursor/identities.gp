\\ Exact identities and local conditions for 8633 V - 8064 sigma(V) = 1 (V odd, coprime to 906465).
A=8633; B=8064;
\\ (1) local residues forced by the equation
print("V mod 8064 = ", lift(Mod(1,8064)/A), " ; non-square V (V=2 mod 3) forces V mod 256 = ", lift(Mod(1,256)/A));
print("sigma(V) mod 89 = ", lift(Mod(-1,89)/B), " ; sigma(V) mod 97 = ", lift(Mod(-1,97)/B));
\\ (2) smallest admissible prime: 1+1/p < A/B
print("least admissible prime factor: ", [p | p<-primes(30), p%2 && p!=3 && p!=5 && p!=7 && (p+1)*B < A*p][1]);
\\ (3) symbolic check of the forced-block identity  d p^a - Y sigma(p^(a-1)) = 1  <=>  (Y mod d) sigma(p^(a-1)) = d-1, p = floor(Y/d)+1
\\ random check: pick U,p,a, set d,Y and verify the algebra  (Y-d(p-1)) * sigma(p^(a-1)) = d - (d p^a - Y sigma(p^(a-1)))
{ for(t=1,2000, my(Y=random(10^12)+1,d=random(10^6)+1,p=random(10^4)+2,a=random(5)+1,S=(p^a-1)/(p-1));
    if((Y-d*(p-1))*S != d-(d*p^a-Y*S), error("identity A"))); print("identity (Y-d(p-1)) sigma(p^(a-1)) = d - c checked on 2000 random cases"); }
\\ (4) chain: if A U - B sigma(U) = 1 and p = B sigma(U)+1, then A U p^a - B sigma(U) sigma(p^a) = 1 for every a (symbolic in p):
{ my(sU='s,U,pp=B*'s+1); U=(1+B*'s)/A; for(a=1,8, if(A*U*pp^a - B*'s*((pp^(a+1)-1)/(pp-1)) != 1, error("chain"))); print("chain identity checked symbolically for a=1..8"); }
\\ (5) pair identity for a coprime split V = W Z: d_W sigma(Z) = 1 + A W (sigma(Z)-Z) when d_V = 1
{ my(W='w,sW='x,Z='z,sZ='y); my(dW=A*W-B*sW); \\ impose A W Z - B sW sZ = 1  -> B sW sZ = A W Z - 1
  if(simplify(dW*sZ - (1 + A*W*(sZ-Z)) - (A*W*Z - B*sW*sZ - 1))!=0, error("pair")); print("pair identity checked symbolically"); }
quit
