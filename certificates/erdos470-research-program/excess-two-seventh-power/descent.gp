\\ Genuine odd-degree 2-descent. Stoll 2001, Corollary 4.7.
F=sum(k=0,7,x^k)-2*x;T=Mod(x,F);K=bnfinit(F,1);
check(ok,msg)=if(!ok,error(msg));
check(polisirreducible(F) && K.index==1 && K.disc==-2^6*29023 && isprime(29023),"discriminant");
check(bnfcertify(K)==1 && K.no==1 && K.sign==[1,3] && K.tu[1]==2,"certified class group");
A=idealprimedec(K,2);check(#A==1 && A[1].e==7 && A[1].f==1,"dyadic factor");
V=[-T^0,1-T-T^2-T^3-T^4-T^5-T^6,-1-T-T^2-T^3-T^4,-1-T-T^3-T^4-T^5];
check(K.fu==V[2..4] && idealhnf(K,-T-T^2)==idealhnf(K,A[1]),"units and uniformizer");
subset(V,mask)={my(z=T^0);for(i=1,#V,if(bittest(mask,i-1),z*=V[i]));z;};
sq(z)=nfislocalpower(K,A[1],z,2);
check(issquare(2*subst(F,x,-25)+O(2^25)) && issquare(2*subst(F,x,-29/2)+O(2^25)),"rational dyadic x");
Q=y^2-2*y-2;L=nfinit(Q);U=idealprimedec(L,2);w=Mod(y,Q);z=2*subst(F,x,w);
check(#U==1 && U[1].e==2 && z==1030*w+758 && nfislocalpower(L,U[1],z,2),"dyadic degree-two point");
W=[2*(-25-T),-29-2*T,T^2-2*T-2]; H=vector(8,i,subset(W,i-1));
for(i=2,8,check(!sq(H[i]),"local generators"));
print("global fundamental-unit norms ",vector(#V,i,norm(V[i])));
print("mask   matching dyadic image masks"); keep=List();
{for(mask=0,15,
 my(a=subset(V,mask));if(!issquare(norm(a)),next());
 my(hits=select(i->sq(a*H[i+1]),[0..7]));print(mask,"   ",hits);
 if(#hits,listput(keep,mask))
)};
check(Vec(keep)==[0,13],"rank upper bound");print("Rank at most one.");
