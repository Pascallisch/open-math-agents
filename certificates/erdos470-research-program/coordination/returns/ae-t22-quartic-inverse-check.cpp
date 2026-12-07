// Thing 2: exact inverse-quotient wheel for the two E942 quartic packets.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using Z=mpz_class; using U=std::uint64_t;
struct M { unsigned p, pop; std::vector<unsigned char> ok; };
struct Case { std::string name; Z A,B,d,K,T,y,split,R; U cap; std::vector<M> sieve; };
static void need(bool ok,const char* what){if(!ok)throw std::runtime_error(what);}
unsigned rem(const Z& a,unsigned p){return mpz_fdiv_ui(a.get_mpz_t(),p);}
Z x(const Case& c,const Z& r){return ((c.d*r-c.A)*r*r*r)-c.A*(r*r+r+1);}
Z w(const Case& c,const Z& r){return c.K+c.T*r;}
unsigned mul(unsigned a,unsigned b,unsigned p){return (a*b)%p;}
unsigned powm(unsigned a,unsigned e,unsigned p){unsigned v=1;for(;e;e>>=1,a=mul(a,a,p))if(e&1)v=mul(v,a,p);return v;}
bool prime(unsigned l){if(l<2)return false;for(unsigned j=2;j*j<=l;j++)if(l%j==0)return false;return true;}
M independently(const Case& c,unsigned p){
 M m{p,0,std::vector<unsigned char>(p)};
 const unsigned a=rem(c.A,p), b=rem(c.B,p), d=rem(c.d,p), k=rem(c.K,p), t=rem(c.T,p);
 for(unsigned r=1;r<p;r++){
  auto r2=mul(r,r,p),r3=mul(r2,r,p),r4=mul(r3,r,p);
  auto X=(mul(d,r4,p)+p-mul(a,(r3+r2+r+1)%p,p))%p;
  auto W=(k+mul(t,r,p))%p,N=(mul(b,r4,p)+p-(157%p))%p;
  if(X==0){if(W==0&&N==0)std::fill(m.ok.begin(),m.ok.end(),1);}
  else if(N!=X)m.ok[mul(W,powm(X,p-2,p),p)]=1;
 }
 for(unsigned char f:m.ok)m.pop+=f;
 return m;
}
void run(Case c,U lo,U hi,bool control){
 need(x(c,c.split)>0&&x(c,c.R)<=w(c,c.R)&&x(c,c.R+1)>w(c,c.R+1),"height bounds");
 Z wcap=w(c,c.split)/x(c,c.split);
 need(wcap==c.cap,"integer quotient bound");
 need(lo>=1&&hi<=c.cap&&lo<=hi,"scope bounds");
 U modulus=1;std::vector<U> allowed{0};
 static constexpr unsigned wheel=8;
 for(unsigned j=0;j<wheel;j++){
   auto&m=c.sieve[j];std::vector<U> n;
   for(U a:allowed)for(unsigned k=0;k<m.p;k++){U b=a+modulus*k;if(m.ok[b%m.p])n.push_back(b);}
   modulus*=m.p;allowed.swap(n);
 }
 std::sort(allowed.begin(),allowed.end());
 need(std::adjacent_find(allowed.begin(),allowed.end())==allowed.end(),"CRT duplicate");
 std::sort(c.sieve.begin()+wheel,c.sieve.end(),[](const auto&a,const auto&b){return a.pop*b.p==b.pop*a.p ? a.p<b.p : a.pop*b.p<b.pop*a.p;});
 { std::vector<unsigned> seen; for(const auto& m:c.sieve)seen.push_back(m.p); std::sort(seen.begin(),seen.end()); need(std::adjacent_find(seen.begin(),seen.end())==seen.end(),"duplicate prime"); need(c.sieve[7].p==19&&std::all_of(c.sieve.begin()+8,c.sieve.end(),[](auto&m){return m.p>19;}),"wheel permutation"); }
 if(control){
   for(U i=1;i<=200000;i++){
    bool before=true;for(unsigned j=0;j<wheel;j++)before&=bool(c.sieve[j].ok[i%c.sieve[j].p]);
    need(before==std::binary_search(allowed.begin(),allowed.end(),i%modulus),"CRT-control mismatch");
   }
 }
 U wheelPositions=0, survived=0, exact=0; std::vector<U> table(c.sieve.size()-wheel);
 const U start=(lo/modulus)*modulus;
 for(U off=start;off<=hi;off+=modulus){
   const U low=lo>off?lo-off:0, high=hi-off;
   for(auto it=std::lower_bound(allowed.begin(),allowed.end(),low);it!=allowed.end()&&*it<=high;++it){
    const U k=off+*it;wheelPositions++;
    unsigned j=wheel;for(;j<c.sieve.size();j++){
     auto&m=c.sieve[j];if(!m.ok[k%m.p])break;
    }
    if(j<c.sieve.size()){table[j-wheel]++;continue;}
    survived++;
    Z a=c.split,b=c.R, K=k;
    while(a<b){Z r=(a+b)/2;if(K*x(c,r)>=w(c,r))b=r;else a=r+1;}
    Z xx=x(c,a); if(K*xx!=w(c,a))continue;
    exact++;Z s=(c.B*a*a*a*a-157)/xx-1;
    std::cout<<"HIT "<<c.name<<" "<<k<<" "<<a<<" "<<s<<"\n";
   }
 }
 U arith=survived;for(auto n:table)arith+=n;need(arith==wheelPositions,"count mismatch");
 std::cout<<"RECEIPT "<<c.name<<" "<<lo<<" "<<hi<<" "<<modulus<<" "<<allowed.size()<<" "<<wheelPositions<<" "<<survived<<" "<<exact<<"\n";
 std::cout<<"FILTERS "<<c.name;for(unsigned j=wheel;j<c.sieve.size();j++)if(table[j-wheel])std::cout<<" "<<c.sieve[j].p<<":"<<table[j-wheel];std::cout<<"\n";
}
int main(int argc,char**argv)try{
 need(argc>=2,"usage: inverse NAME [lo hi]");
 const std::string requested=argv[1];bool done=false;
 for(Case c;std::cin>>c.name;){
  c.sieve.clear();
  unsigned count=0;need(bool(std::cin>>c.A>>c.B>>c.d>>c.K>>c.T>>c.y>>c.split>>c.R>>c.cap>>count),"parse case");
  need(count==303&&c.d==c.B-c.A&&c.K==c.B*(c.A-157)&&c.T==157*c.d&&c.y==c.A/c.d+2,"seed plan");
  unsigned want=2;
  for(unsigned j=0;j<count;j++){
   unsigned p=0,n=0;need(bool(std::cin>>p>>n),"parse mod");
   need(p==want&&p<=1999&&n<=p,"wrong prime order");
   do{++want;}while(!prime(want));
   M m=independently(c,p);
   need(n==m.pop,"wrong modular count");
   unsigned last=0;
   for(unsigned i=0;i<n;i++){unsigned k=0;need(bool(std::cin>>k),"parse residue");need(k<p&&m.ok[k]&&(i==0||last<k),"wrong residue");last=k;}
   c.sieve.push_back(std::move(m));
  }
  need(c.sieve.back().p==1999,"wrong prime endpoint");
  if(c.name!=requested)continue;
  run(c,argc>=3?std::stoull(argv[2]):1,argc>=4?std::stoull(argv[3]):c.cap,true);done=true;
 }
 need(done,"case missing");return 0;
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
