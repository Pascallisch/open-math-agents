\\ Independent director check of the upper bound for the monic Jacobian.
f=x^5+x^4+x^3+x^2-x+1;
K=bnfinit(f,1); t=Mod(x,f);
A=idealprimedec(K,2); B=idealprimedec(K,547);
print("class number, certification, field discriminant, order index: ",[K.no,bnfcertify(K),K.disc,K.index]);
if(K.no!=1 || bnfcertify(K)!=1,error("unconditional field certification failed"));
allpr=concat(A,B);
gens=concat([-1],K.fu);
for(i=1,#allpr,gens=concat(gens,nfbasistoalg(K,bnfisprincipal(K,allpr[i])[2])));
localrep(pr,v)={return(prod(j=1,#pr,nfislocalpower(K,pr[j],v,2)));};
allprod(bases)={my(res=[Mod(1,f)]);for(j=1,#bases,res=concat(res,vector(#res,k,res[k]*bases[j])));return(res);};
\\ degree-one images for rational local x, plus product of conjugates for the quadratic.
quad=y^2-y-3; L=nfinit(quad); qpr=idealprimedec(L,2); w=Mod(y,quad);
if(#qpr!=1 || !nfislocalpower(L,qpr[1],2*subst(f,x,w),2),error("quadratic point"));
for(i=1,2,if(!issquare(2*subst(f,x,[13,3/2][i])+O(2^25)),error("point at 2")));
if(!issquare(2*subst(f,x,3)+O(547^8)),error("point at 547"));
I2=allprod([2*(13-t),2*(3/2-t),t^2-t-3]); I547=allprod([2*(3-t)]);
for(i=1,#I2,for(j=1,i-1,if(localrep(A,I2[i]*I2[j]),error("dependent at 2"))));
for(i=1,#I547,for(j=1,i-1,if(localrep(B,I547[i]*I547[j]),error("dependent at 547"))));
print("irreducible local factors, actual generators: ",[[#A,#B],[#I2,#I547]]);
classes=allprod(gens);
normed=select(u->issquare(norm(u)),classes);
pass2=select(u->sum(i=1,#I2,localrep(A,u*I2[i]))>0,normed);
passboth=select(u->sum(i=1,#I547,localrep(B,u*I547[i]))>0,pass2);
print("global classes, square norm, pass 2, pass both: ",[#classes,#normed,#pass2,#passboth]);
print("survivors: ",passboth);
if(#A!=2 || #B!=2 || #passboth!=2,error("rank check failed"));
quit;
