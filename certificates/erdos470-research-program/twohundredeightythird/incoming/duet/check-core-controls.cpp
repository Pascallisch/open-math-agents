// Independent odd divisor sieve and maximal-divisor test for Duet checkpoint 41.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <array>
int main() {
 constexpr int limit=10000000;
 std::vector<uint32_t> sig(limit/2+1,0);
 for(int d=1;d<=limit;d+=2)
   for(int n=d;n<=limit;n+=2*d) sig[n/2]+=d;
 auto S=[&](int n)->int64_t{return sig[n/2];};
 std::vector<int> primes;
 for(int p=3;p*p<=limit;p+=2){
   bool ok=true;
   for(int r:primes){if(r*r>p)break;if(p%r==0){ok=false;break;}}
   if(ok) primes.push_back(p);
 }
 int abundant=0,primitive=0,deletions=0;
 std::array<std::array<int,3>,2> fail{};
 for(int n=1;n<=limit;n+=2) {
   int64_t E=S(n)-2LL*n;
   if(E<=0)continue;
   abundant++;
   struct Block{int p,e,A;};
   std::vector<Block> b;
   int m=n;
   for(int p:primes){
     if(p*p>m)break;
     int e=0,A=1;
     while(m%p==0){m/=p;e++;A*=p;}
     if(e)b.push_back({p,e,A});
   }
   if(m>1)b.push_back({m,1,m});
   bool prim=true;
   for(auto z:b){
     int H=n/z.A;
     int64_t delta=2LL*H-S(H),t=(z.A-1)/(z.p-1);
     int64_t F=2LL*H-z.p*delta;
     assert(delta*S(z.A)==2LL*H*t-E);
     assert(F>0 && F*t==delta+E);
     if(z.e==1)assert(delta*z.p*(z.p+1)+E*z.p==2LL*n);
     if(S(n/z.p)>=2LL*(n/z.p))prim=false;
     deletions++;
   }
   if(!prim)continue;
   primitive++;
   std::vector<int> ds{1};
   for(auto z:b){
     int sz=ds.size(),a=1;
     for(int j=1;j<=z.e;j++){
       a*=z.p;
       for(int i=0;i<sz;i++)ds.push_back(ds[i]*a);
     }
   }
   std::array<std::array<bool,3>,2> found{};
   std::array<int64_t,2> mins{1LL<<62,1LL<<62};
   for(int h:ds){
     if(h==n)continue;
     int64_t d=2LL*h-S(h);
     assert(d>0);
     bool compat=(S(n)%S(h)==0),unit=std::gcd(h,n/h)==1;
     if(unit)assert(compat);
     for(int w=0;w<2;w++){
       bool size=w==0? 1LL*h*h>n : (__int128)h*h*h>1LL*n*n;
       if(!size)continue;
       mins[w]=std::min(mins[w],d);
       if(d>E)continue;
       found[w][2]=true;
       if(compat)found[w][0]=true;
       if(unit)found[w][1]=true;
     }
   }
   for(int w=0;w<2;w++)for(int c=0;c<3;c++)fail[w][c]+=!found[w][c];
   if(n==8925 || n==442365 || n==351351)
     std::cout<<"control "<<n<<" E "<<E<<" minimum deficiency "<<mins[0]<<" "<<mins[1]<<"\n";
 }
 std::cout<<"abundant "<<abundant<<" primitive "<<primitive<<" deletions "<<deletions<<"\n";
 for(int w=0;w<2;w++)std::cout<<"fails "<<w<<" "<<fail[w][0]<<" "<<fail[w][1]<<" "<<fail[w][2]<<"\n";
 assert(abundant==20661&&primitive==1547&&deletions==98666);
 assert((fail[0]==std::array<int,3>{16,19,14}));
 assert((fail[1]==std::array<int,3>{188,197,129}));
}
