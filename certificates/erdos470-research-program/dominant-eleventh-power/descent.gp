\\ Degree-eleven dominant E=2 curve. GP 2.17.2.
default(parisizemax,1000000000);
check(ok,msg)=if(!ok,error(msg));
a=11;F=sum(k=0,a,x^k)-2*x;T=Mod(x,F);K=bnfinit(F,1);A=idealprimedec(K,2);
check(polisirreducible(F) && K.index==1 && poldisc(F)==K.disc && K.disc==-2^10*31*239*71699 && isprime(31) && isprime(239) && isprime(71699),"field");
check(K.no==1 && bnfcertify(K)==1,"certified class number");
check(vector(#A,i,[A[i].e,A[i].f])==[[3,1],[4,2]],"dyadic factors");
S=concat(concat([-T^0],K.fu),vector(#A,k,nfbasistoalg(K,bnfisprincipal(K,A[k])[2])));
print("field discriminant, power-basis index, signature, class number ",[K.disc,K.index,K.sign,K.no]);
print("generators, as polynomials in T, in mask bit order ",vector(#S,i,lift(S[i])));
print("individual norms ",vector(#S,i,norm(S[i])));
print("dyadic generator valuations ",matrix(#A,#S,i,j,idealval(K,S[j],A[i])));
subset(V,mask)={my(z=T^0);for(i=1,#V,if(bittest(mask,i-1),z*=V[i]));z;};
G=select(i->issquare(norm(subset(S,i))),[0..2^#S-1]);
check(#G==64,"global norm squareclasses");print("global norm-square masks ",G);
test(z,lbl)={my(row=matrix(#A,#S,k,i,nfhilbert(K,S[i],z,A[k])));print(lbl," local Hilbert signs ",row);G=select(m->prod(k=1,#A,prod(i=1,#S,if(bittest(m,i-1),row[k,i],1)))==1,G);print("survivors ",G);};
for(i=1,2,r=[-29,-29/2][i];check(issquare(2*subst(F,x,r)+O(2^60)),"rational local point");test(2*(r-T),r);check(#G==64/2^i,"linear cut"));
{for(i=1,2,my(q=[y^2-2*y-2,y^2+3*y+1][i],Kq=nfinit(q),B=idealprimedec(Kq,2),w=Mod(y,q));check(#B==1 && polisirreducible(q) && nfislocalpower(Kq,B[1],2*subst(F,x,w),2),"degree two local point");print(q," local square value, ramification/residue degrees ",[lift(2*subst(F,x,w)),B[1].e,B[1].f]);test(4*subst(q,y,T),q);check(#G==16/2^i,"quadratic cut"));}
check(G==[0,51,149,166],"rank upper bound");print("Rank at most two.");
