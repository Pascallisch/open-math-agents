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
\\ (4) retraction of the chain: under A U - B sigma(U) = 1 the would-be prime B sigma(U)+1 equals A U = 89*97*U (composite).
{ my(sU='s); my(U=(1+B*sU)/A); if(B*sU+1 != A*U, error("retract")); print("B sigma(U)+1 = A U identically: the chain prime is 8633 U, never fresh"); }
\\ (4b) V = 5 mod 9 is not a k-th power for 2|k or 3|k (squares and cubes of units mod 9 avoid 5)
{ my(sq=Set(vector(9,x,(x^2)%9)), cu=Set(vector(9,x,(x^3)%9))); if(setsearch(sq,5)||setsearch(cu,5), error("mod9")); print("squares mod 9 ",sq," cubes mod 9 ",cu,": 5 is neither"); }
\\ (5) pair identity for a coprime split V = W Z: d_W sigma(Z) = 1 + A W (sigma(Z)-Z) when d_V = 1
{ my(W='w,sW='x,Z='z,sZ='y); my(dW=A*W-B*sW); \\ impose A W Z - B sW sZ = 1  -> B sW sZ = A W Z - 1
  if(simplify(dW*sZ - (1 + A*W*(sZ-Z)) - (A*W*Z - B*sW*sZ - 1))!=0, error("pair")); print("pair identity checked symbolically"); }
quit
