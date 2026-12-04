\\ Exact 2-descent upper certificate for y^2=2F(x), PARI/GP 2.17.2.
F=x^5+x^4+x^3+x^2-x+1;
T=Mod(x,F);
K=bnfinit(F,1);
check(ok,msg)=if(!ok,error(msg));
check(polisirreducible(F) && K.disc==8752 && K.index==1,"field");
check(bnfcertify(K)==1 && K.no==1 && K.sign==[1,2],"unconditional BNF");
A=idealprimedec(K,2); B=idealprimedec(K,547); S=concat(A,B);
check(vector(#S,j,[S[j].e,S[j].f])==[[1,1],[2,2],[2,1],[1,3]],"ramification");
V=[-T^0,T,-T^4-T^3-2*T^2-T,T^2+T,T^2+T+1,2*T^4+T^3+3*T-3,-7*T^4-23*T^3-24*T^2-4*T+37];
check(K.fu==V[2..3] && K.tu[1]==2,"fundamental units");
for(j=1,#S,check(idealhnf(K,V[j+3])==idealhnf(K,S[j]),"principal ideal generators"));
print("degree 5 field: discriminant ",K.disc,", class number ",K.no,", (r1,r2)=",K.sign);
print("generator norms ",vector(#V,j,norm(V[j])));

squareclass(V,n)={my(z=Mod(1,F));for(i=1,#V,if(bittest(n,i-1),z*=V[i]));z;};
locsquare(P,a)=prod(j=1,#P,nfislocalpower(K,P[j],a,2));
hit(P,list,a)={for(j=1,#list,if(locsquare(P,list[j]*a),return(j-1)));-1;};
localpoint(p,u)=issquare(2*subst(F,x,u)+O(p^25));
check(localpoint(2,13) && localpoint(2,3/2) && localpoint(547,3),"local degree one points");
Q=y^2-y-3; L=nfinit(Q); w=Mod(y,Q); U=idealprimedec(L,2);
check(#U==1 && U[1].f==2 && 2*subst(F,x,w)==60*w+80 && nfislocalpower(L,U[1],60*w+80,2),"dyadic quadratic point");
localA=[2*(13-T),3-2*T,T^2-T-3];localB=[2*(3-T)];
imgA=vector(8,i,squareclass(localA,i-1));imgB=vector(2,i,squareclass(localB,i-1));
for(i=2,#imgA,check(!locsquare(A,imgA[i]),"dyadic basis dependent"));
check(!locsquare(B,imgB[2]),"547 basis dependent");

symbols(P,u,z)=vector(#P,i,nfhilbert(K,2*(u-T),z,P[i]));
print("mask  local-image masks at 2,547 (-1 absent)  Hilbert vectors at (2,-107),(2,-125/2),(547,3)");
keep=List(); hilkeep=List(); num=0;
{for(mask=0,127,
  my(z=squareclass(V,mask));
  if(!issquare(norm(z)),next());
  num++;
  my(a=hit(A,imgA,z),b=hit(B,imgB,z));
  my(h1=symbols(A,-107,z),h2=symbols(A,-125/2,z),h3=symbols(B,3,z));
  print(mask,"  ",[a,b],"  ",[h1,h2,h3]);
  if(a>=0 && b>=0,listput(keep,mask));
  if(vecprod(h1)==1 && vecprod(h2)==1 && vecprod(h3)==1,listput(hilkeep,mask));
)};
check(localpoint(2,-107) && localpoint(2,-125/2),"Hilbert test point");
check(num==16 && Vec(keep)==[0,19] && Vec(hilkeep)==[0,19],"rank upper bound");
print("Both local methods leave masks ",Vec(keep),". Rank at most one.");
