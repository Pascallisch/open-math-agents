// Thing 2: direct E942 quartic wheel with an entirely integer interval screen.
#include <gmpxx.h>
#include <array>
#include <cfenv>
#include <cmath>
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
  if((X==0&&W==0&&N==0)||(X!=0&&N!=X))m.ok[r]=1;
 }
 for(unsigned char f:m.ok)m.pop+=f;
 return m;
}
using V=unsigned __int128;
V truncscale(const Z& n,int e){
 need(n>0,"nonpositive coefficient");
 Z hi;
 if(e>=0) hi=n<<e; else hi=n>>(-e);
 need(mpz_sizeinbase(hi.get_mpz_t(),2)<=124,"scaled coefficient overflow");
 Z top=hi>>64;
 return (V(top.get_ui())<<64)|V(hi.get_ui());
}
void run(Case c,U lo,U hi,bool control){
 static_assert(sizeof(unsigned long)==8);
 need(x(c,c.split)>0&&x(c,c.R)<=w(c,c.R)&&x(c,c.R+1)>w(c,c.R+1),"height bounds");
 Z wcap=w(c,c.split)/x(c,c.split), h=c.split-c.y;
 need(wcap==c.cap&&lo<=hi&&hi<h,"direct scope bounds");
 U modulus=1;std::vector<U> allowed{0};
 static constexpr unsigned wheel=8;
 for(unsigned j=0;j<wheel;j++){
   auto&m=c.sieve[j];std::vector<U> n;
   const U base=rem(c.y,m.p);
   for(U a:allowed)for(unsigned k=0;k<m.p;k++){U b=a+modulus*k;if(m.ok[(base+b)%m.p])n.push_back(b);}
   modulus*=m.p;allowed.swap(n);
 }
 std::sort(allowed.begin(),allowed.end());
 need(std::adjacent_find(allowed.begin(),allowed.end())==allowed.end(),"CRT duplicate");
 if(control){
   for(U i=0;i<=200000;i++){
    bool before=true;for(unsigned j=0;j<wheel;j++)before&=bool(c.sieve[j].ok[(i+rem(c.y,c.sieve[j].p))%c.sieve[j].p]);
    need(before==std::binary_search(allowed.begin(),allowed.end(),i%modulus),"CRT-control mismatch");
   }
 }
 const Z y=c.y;
 std::array<Z,5> z={x(c,y),4*c.d*y*y*y-c.A*(3*y*y+2*y+1),6*c.d*y*y-c.A*(3*y+1),4*c.d*y-c.A,c.d};
 unsigned b=mpz_sizeinbase(h.get_mpz_t(),2);
 need(b>0&&b<=40,"offset width");
 Z endpoint=y+(Z(1)<<b),limit=w(c,endpoint);
 need(x(c,endpoint)<=limit,"scale for both polynomials");
 int e=int(mpz_sizeinbase(limit.get_mpz_t(),2))-124;
 std::array<V,5> a;for(unsigned j=0;j<5;j++)a[j]=truncscale(z[j],int(j*b)-e);
 const V w0=truncscale(w(c,y),-e),w1=truncscale(c.T,int(b)-e);
 auto shiftmul=[&](V a,U t){
   // Exact (a*t)>>b without forming the up-to-164-bit product.
   // b<=40, so the high-limb contribution is an integer.
   return (((a>>64)*t)<<(64-b))+((V(U(a))*t)>>b);
 };
 auto test=[&](U t){
   V Xcoarse=a[4];for(int i=3;i>=0;--i)Xcoarse=shiftmul(Xcoarse,t)+a[i];
   V Wcoarse=shiftmul(w1,t)+w0;
   // All terms are nonnegative, with t/2^b <= 1. Downward
   // coefficient rounding plus four Horner floors loses <9
   // units for x; at most two coefficient floors and one Horner
   // floor lose <3 for W. All Horner outputs fit 124 bits.
   if(Xcoarse==0)return true;
   // The interval contains an integer iff its nearest two candidates
   // around Wcoarse/Xcoarse do. Test both with a single division.
   V k=Wcoarse/Xcoarse;
   return k*(Xcoarse+9)>=Wcoarse || (k+1)*Xcoarse<=Wcoarse+3;
 };
 if(control){
   for(U t=0;t<200000;t++){
    Z r=y+t; const auto xx=x(c,r), ww=w(c,r);
    Z hor=z[4];for(int i=3;i>=0;--i)hor=hor*t+z[i];
    need(hor==xx,"Taylor coefficients");
    if(ww%xx==0)need(test(t),"exact-positive control");
   }
 }
 U wheelPositions=0, fallback=0, exact=0;
 const U start=(lo/modulus)*modulus;
 for(U off=start;off<=hi;off+=modulus){
   const U low=lo>off?lo-off:0, high=hi-off;
   for(auto it=std::lower_bound(allowed.begin(),allowed.end(),low);it!=allowed.end()&&*it<=high;++it){
    U t=off+*it;wheelPositions++;
    if(!test(t))continue;
    fallback++;
    Z r=y+t,xx=x(c,r),ww=w(c,r);
    if(ww%xx!=0)continue;
    exact++;Z s=(c.B*r*r*r*r-157)/xx-1;
    std::cout<<"HIT "<<c.name<<" "<<t<<" "<<r<<" "<<s<<char(10);
   }
 }
 std::cout<<"DIRECT-INT "<<c.name<<" "<<lo<<" "<<hi<<" "<<modulus<<" "<<allowed.size()<<" "<<wheelPositions<<" "<<fallback<<" "<<exact<<char(10);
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
  Z gap=c.split-c.y;need(gap>0&&mpz_fits_ulong_p(gap.get_mpz_t()),"direct gap");
  run(c,argc>=3?std::stoull(argv[2]):0,argc>=4?std::stoull(argv[3]):gap.get_ui()-1,true);done=true;
 }
 need(done,"case missing");return 0;
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
