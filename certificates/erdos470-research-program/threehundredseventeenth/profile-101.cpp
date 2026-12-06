// All-height p1=101 forces b=1 before this profile begins.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <gmpxx.h>
#include <numeric>
#include <vector>
using U=uint64_t; using W=__uint128_t;
W pw(W x,int a){W m=1;while(a--)m*=x;return m;}
const W Hmin=3*pw(10,32);
using Z=mpz_class;
Z exact(W x){return (Z(U(x>>64))<<64)+U(x);}
bool mask(U p){return p%5!=4&&p%7!=6&&p%13!=12;}
constexpr U Pcap=55000000, X=105*169*101,Y=35136*102;
U order_cap(U M,U S,int r){
  
  auto ok=[&](U q){
    if(q<=1000000000){
      W a=pw(W(q)+1,r),b=pw(q,r);
      if(a<=(~W(0)-6)/S && b<=(~W(0))/(2*M))
        return W(S)*a+6>=W(2)*M*b;
    }
    Z a,b;mpz_ui_pow_ui(a.get_mpz_t(),q+1,r);mpz_ui_pow_ui(b.get_mpz_t(),q,r);
    return Z(S)*a+6>=Z(2*M)*b;
  };
  U lo=1,hi=2;
  while(ok(hi))hi*=2;
  while(hi-lo>1){U t=lo+(hi-lo)/2;if(ok(t))lo=t;else hi=t;}
  return lo;
}
bool height(U M,U S,U D,U q){
 // All in this profile are at most 2*Y-scale until multiplied by q.
 // Use exact quotient comparison using height floor in the rare overflow corner.
 const W a=W(M)*q,b=W(S)*(q+1)+6,c=W(D)*q-S;
 if(a>(~W(0))/b){
   if(c>(~W(0))/Hmin) return exact(a)*exact(b)>exact(Hmin)*exact(c);
   return true;
 }
 if(c>(~W(0))/Hmin)return false;
 return a*b>Hmin*c;
}
void out(W x){if(x>=10)out(x/10);std::cout<<char('0'+x%10);}
int main(){
  std::vector<bool> cmp(Pcap/2+1);
  for(U p=3;p*p<=Pcap;p+=2)if(!cmp[p/2])
    for(U n=p*p;n<=Pcap;n+=2*p)cmp[n/2]=true;
  std::vector<U> primes;
  for(U n=103;n<=Pcap;n+=2)if(!cmp[n/2]&&mask(n))primes.push_back(n);
  U p_lo=Y/(2*X-Y)+1,p_hi=order_cap(X,Y,4);
  auto qp=std::lower_bound(primes.begin(),primes.end(),p_lo);
  U pp=0,rr=0,good=0,skgcd=0,wide=0,maxq=0;
  W span=0;
  std::array<U,4> ext={};
  for(;qp!=primes.end()&&*qp<=p_hi;++qp){
    U p=*qp,M2=X*p,S2=Y*(p+1),D2=2*M2-S2;
    if(6%std::gcd(2*M2,S2))continue;
    ++pp;
    U lo=std::max(p+1,S2/D2+1),hi=order_cap(M2,S2,3);
    if(hi>Pcap)return 2;
    for(auto it=std::lower_bound(qp+1,primes.end(),lo);it!=primes.end()&&*it<=hi;++it){
      U r=*it,M=M2*r,S=S2*(r+1),D=2*M-S;++rr;
      if(6%std::gcd(2*M,S)){++skgcd;continue;}
      U lo4=std::max(r+1,S/D+1),hi4=order_cap(M,S,2);
      if(lo4>hi4||!height(M,S,D,lo4))continue;
      U a=lo4,b=hi4;
      while(b-a>1){U mid=a+(b-a)/2;if(height(M,S,D,mid))a=mid;else b=mid;}
      if(!height(M,S,D,b))hi4=a;else hi4=b;
      ++good;span+=hi4-lo4+1;
      if(hi4>Pcap)++wide;
      if(hi4>maxq){maxq=hi4;ext={p,r,lo4,hi4};}
    }
  }
  std::cout<<"p2 "<<p_lo<<" "<<p_hi<<"; counts "<<pp<<" "<<rr<<" gcd-reject "<<skgcd<<" height survivors "<<good<<" wide "<<wide<<" summed q4 span ";out(span);std::cout<<"\n";
  std::cout<<"max";for(U a:ext)std::cout<<" "<<a;std::cout<<"\n";
}
