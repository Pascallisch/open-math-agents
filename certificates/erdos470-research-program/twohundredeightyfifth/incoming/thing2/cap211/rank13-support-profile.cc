#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using Z=mpz_class;
using U=unsigned long;
using Bits=unsigned;
constexpr int cnt=6, last=cnt-1, penult=cnt-2;
using V=std::array<U,cnt>;
using Small=std::array<Z,256>;
constexpr int cacheS=128;
std::array<std::array<Z,cacheS>,cnt> powers;
V P{},A{};
int n=1;
uint64_t coreCount=0, ceilCount=0, solveCount=0, boxesCount=0, hits=0;
bool inv(unsigned a,int i){return (a>>i)&1;}
unsigned readd(unsigned mask,int i){return mask|(1U<<i);}
bool isprime(U p){
 if(p<2)return false;
 if(!(p&1))return p==2;
 for(U q:{3ul,5ul,7ul,11ul,13ul,17ul,19ul,23ul,29ul,31ul,37ul})if(!(p%q))return p==q;
 auto mul=[p](U a,U b){return (U)(((__uint128_t)a*b)%p);};
 U d=p-1;unsigned s=__builtin_ctzl(d);d>>=s;
 for(U a:{2ul,325ul,9375ul,28178ul,450775ul,9780504ul,1795265022ul}){
  a%=p;if(!a)continue;U x=1;
  for(U e=d;e;e>>=1,a=mul(a,a))if(e&1)x=mul(x,a);
  if(x==1||x==p-1)continue;
  unsigned k=1;for(;k<s;k++){x=mul(x,x);if(x==p-1)break;}
  if(k==s)return false;
 }
 return true;
}
void setp(int i,U p){P[i]=p;powers[i][0]=1; for(int j=1;j<7;j++)powers[i][j]=powers[i][j-1]*p;for(int j=7;j<cacheS && powers[i][j]!=0;j++)powers[i][j]=0;}
Z power(int i,U a){if(a<7)return powers[i][a];Z x;mpz_ui_pow_ui(x.get_mpz_t(),P[i],a);return x;}
struct Rat {Z v,w,h;};
Rat calc(unsigned free,bool hi,int count){
 Z x=power(0,A[0]);
 Rat r{208*x-16,105*x,105*x};
 if(hi && inv(free,0)) {r.v=208;r.w=105;}
 for(int i=1;i<count;i++){
   if(hi && inv(free,i)){r.v*=P[i];r.w*=P[i]-1;}
   else{Z x=power(i,A[i]);r.h*=x;r.w*=x;r.v*=(P[i]*x-1)/(P[i]-1);}
 }
 return r;
}
bool blocked(unsigned free){
 if(!inv(free,0)){Z s=208*power(0,A[0])-16;for(int i=1;i<n;i++)if(mpz_divisible_ui_p(s.get_mpz_t(),P[i]))return true;}
 for(int i=1;i<n;i++) if(!inv(free,i)){
  Z sig=(power(i,A[i]+1)-1)/(P[i]-1);
  for(U z:{5ul,7ul,13ul})if(mpz_divisible_ui_p(sig.get_mpz_t(),z))return true;
  for(int j=1;j<n;j++)if(j!=i&&mpz_divisible_ui_p(sig.get_mpz_t(),P[j]))return true;
 }
 return false;
}
struct Frac{Z v,w;};
int next(unsigned free,int cursor) {
 for(int j=0;j<n;j++){int i=(cursor+j)%n;if(inv(free,i))return i;}
 throw std::logic_error("empty");
}
Frac ceiling(unsigned free,int cursor){
 ++ceilCount; if(blocked(free))return {0,1};
 Rat l=calc(free,false,n);if(l.v>=2*l.w)return {0,1};
 Rat r=calc(free,true,n);if(r.v<2*r.w)return {r.v,r.w};
 int i=next(free,cursor);U step=i==0?2:1;
 Frac v=ceiling(free^(1U<<i),i+1);
 A[i]+=step; Frac w=ceiling(free,i+1);A[i]-=step;
 return v.v*w.w<w.v*v.w?w:v;
}
bool exceeds(Rat const&r){return r.v>=2*r.w;}
void report(){
 ++hits;std::cout<<"HIT ";
 for(int i=0;i<n;i++)std::cout<<P[i]<<"^"<<A[i]<<" ";
 std::cout<<calc(0,false,n).h<<std::endl;
}
void invert(){
 Rat t=calc(0,false,penult+1);Z D=2*t.w-t.v;
 if(D<=6)return;
 Z c=2*t.w-P[last]*D;
 if(c<=0)return;
 Z n=D-6;if(n%c!=0)return;
 Z val=n/c, pow=1,sum=1;
 U b=1;
 while(sum<val){pow*=P[last];sum+=pow;++b;}
 if(sum==val&&b>=A[last]){U old=A[last];A[last]=b;report();A[last]=old;}
}
void solve(unsigned free,int cursor){
 ++solveCount;
 if(blocked(free))return;
 if(free==(1U<<last)){invert();return;}
 Rat l=calc(free,false,n);if(exceeds(l))return;
 Rat u=calc(free,true,n);
 Z g=2*u.w-u.v;if(g>0&&l.h*g>6*u.w)return;
 if(!free){if(2*l.w-l.v==6)report();return;}
 int i=next(free,cursor);U step=i==0?2:1;
 solve(free^(1U<<i),i+1);
 A[i]+=step;solve(free,i+1);A[i]-=step;
}
U safe(Z const&x){if(x<0||!x.fits_ulong_p())throw std::overflow_error("prime bound");return x.get_ui();}
void launch(U q,unsigned free){
 n=cnt;setp(last,q);A[last]=1;solve(free|(1U<<last),0);n=last;
}
void cores(unsigned free,int cursor){
 ++boxesCount;
 if(blocked(free))return;
 Rat l=calc(free,false,n);if(exceeds(l))return;
 Rat u=calc(free,true,n);Z g=2*u.w-u.v;
 if(g>0){
  Z ld=2*l.w-l.v;
  U start=std::max(P[penult]+2,safe(2*l.w/ld)), finish=safe((2*u.w+g-1)/g)-1;
  if(finish<start)return;
  if(finish-start<=5||!free){
   for(U q=start|1;q<=finish;q+=2)if(isprime(q))launch(q,free);
   return;
  }
 }
 if(!free)throw std::logic_error("failed split");
 int i=next(free,cursor); U step=i==0?2:1;
 cores(free^(1U<<i),i+1);
 A[i]+=step;cores(free,i+1);A[i]-=step;
}
U thirdLo=0,thirdHi=0,report3=0;
void all(int remaining,U lo2=0,U hi2=0){
 if(remaining==1){++coreCount;cores((1U<<last)-1,0);return;}
 Frac c=ceiling((1U<<n)-1,0);if(c.v==0)return;
 if(n==4) {
  auto possible=[&](U p) {
    Z v,w;
    mpz_ui_pow_ui(v.get_mpz_t(),p,remaining);
    mpz_ui_pow_ui(w.get_mpz_t(),p-1,remaining);
    Z H=17745*v;
    return c.v*v*H>=(2*H-6)*c.w*w;
  };
  U lo=P[n-1]+2;
  if(!possible(lo))return;
  U hi=lo+1;
  while(possible(hi))hi*=2;
  while(hi>lo+1){U mid=lo+(hi-lo)/2;if(possible(mid))lo=mid;else hi=mid;}
  std::cout << P[2] << " " << P[3] << " " << lo << "\n";
  return;
 }

 for(U p=std::max(P[n-1]+2,lo2)|1;;p+=2){
  if(hi2&&p>hi2)return;
  Z v,w;
  mpz_ui_pow_ui(v.get_mpz_t(),p,remaining);
  mpz_ui_pow_ui(w.get_mpz_t(),p-1,remaining);
  Z H=17745*v;
  if(c.v*v*H<(2*H-6)*c.w*w)return;
  if(!isprime(p))continue;
  int before=n;setp(n,p);A[n]=1;n++;
  if(before==2)all(remaining-1,thirdLo,thirdHi);else all(remaining-1);
  n=before;
  if(n==3&&p>=report3){std::cerr<<"p3="<<p<<" supports="<<coreCount<<" core_boxes="<<boxesCount<<" solve_boxes="<<solveCount<<" hits="<<hits<<std::endl;report3=p+100000;}
  if(n==2)std::cerr<<"p2="<<p<<" supports="<<coreCount<<" core_boxes="<<boxesCount<<" solve_boxes="<<solveCount<<" hits="<<hits<<std::endl;
 }
}
int main(int argc,char**argv){
 U p=std::stoul(argv[1]);
 setp(0,13);A[0]=2;setp(1,p);A[1]=1;n=2;
 if(argc>4){thirdLo=std::stoul(argv[4]);if(argc>5)thirdHi=std::stoul(argv[5]);}
 all(cnt-2,argc>2?std::stoul(argv[2]):0,argc>3?std::stoul(argv[3]):0);
 std::cout<<"DONE "<<p<<" supports="<<coreCount<<" core_boxes="<<boxesCount<<" solve_boxes="<<solveCount<<" ceiling_boxes="<<ceilCount<<" hits="<<hits<<std::endl;
}
