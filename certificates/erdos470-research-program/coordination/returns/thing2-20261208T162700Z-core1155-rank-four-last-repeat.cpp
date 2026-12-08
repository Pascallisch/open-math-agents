// Signed: Thing 2. Exhaustive fixed first three heights (1,1,1), terminal height >=2.
#include <cstdint>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
using U=__uint128_t; using Z=uint64_t;
struct Pair {Z p,q,S,F,lo,hi;};
int main(){
 // Saturation cutoffs p<1600, q<200001.
 {U p=1600,q=200001,m=389;
 assert(384*p*p*p*p*(p*p*p*p)<(385*p*p*p*p-1)*(p-1)*(p-1)*(p-1)*(p-1));
 assert(384*(m+1)*(q+1)*q*(m*q*q*q)<(385*m*q*q*q-1)*m*(q-1)*(q-1));}
 const int M=200000;
 std::vector<bool> small(M+1);
 std::vector<int> ps;
 for(int p=2;p<=M;++p)if(!small[p]){
   if(p>=389)ps.push_back(p);
   if(1LL*p*p<=M)for(int m=p*p;m<=M;m+=p)small[m]=true;
 }
 std::vector<Pair> pairs; Z cap=0;
 for(Z p:ps){
  if(p>=1600)break;
  for(Z q:ps)if(q>p){
    U P=p,Q=q;
    if(384*(P+1)*(Q+1)*Q*(P*Q*Q*Q)<=(385*P*Q*Q*Q-1)*P*(Q-1)*(Q-1))break;
    Z S=384*(p+1)*(q+1), lhs=385*p*q;
    if(lhs<=S)continue;
    Z F=lhs-S;
    Z lo=std::max(q+1,S/F+1),hi=2*S/F;
    if(lo>hi)continue;
    pairs.push_back({p,q,S,F,lo,hi});cap=std::max(cap,hi);
  }
 }
 // This checked cap is for storage only, not a search cutoff.
 assert(cap<1000000000ULL);
 std::vector<Z> flags((cap+64)/64);
 auto marked=[&](Z n){return flags[n>>6]&(1ULL<<((n>>1)&31));};
 auto mark=[&](Z n){flags[n>>6]|=1ULL<<((n>>1)&31);};
 for(Z p=3;p*p<=cap;p+=2)if(!marked(p))for(Z x=p*p;x<=cap;x+=2*p)mark(x);
 Z nTriples=0,nMod=0,nHit=0,nRepeatBounds=0;
 for(auto [p,q,S,F,lo,hi]:pairs)for(Z s=lo|1;s<=hi;s+=2)if(!marked(s)){
   ++nTriples;
   U V=U(S)*(s+1), D=U(F)*s-S, n=V+1;
   assert(D>0);
   U r=(n+D-1)/D;
   if(r<=s || !(r&1) || r>n/r)continue;
   ++nRepeatBounds;
   U r2=r*r;
   if((n-r)%r2)continue;
   ++nMod;
   // D=385*p*q*s-384*sigma(p*q*s); (385*p*q*s-D*r) r^c = n-r.
   U full=U(385)*p*q*s, w=n-r;
   if(D*r>=full)continue; // w>0, so only a positive coefficient can work.
   U coeff=full-D*r;
   if(w%coeff)continue;
   w/=coeff; int c=0;
   while(w%r==0){w/=r;++c;}
   if(w==1 && c>=2){
     ++nHit;
     std::cout<<"integer repeated terminal: "<<p<<" "<<q<<" "<<s<<" "<<(Z)r<<" "<<c<<"\n";
   }
 }
 std::cout<<"pairs "<<pairs.size()<<" cap "<<cap<<" prime triples "<<nTriples
          <<" repeated-size passes "<<nRepeatBounds<<" mod r^2 passes "<<nMod<<" hits "<<nHit<<"\n";
 assert(nHit==0);
}
