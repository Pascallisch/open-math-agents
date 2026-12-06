// Independent exact audit: five increasing singleton primes in a deficiency-six
// core 105*13^14*product, no prime row above 4363 and H>3e32.
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
void pp(W a){if(a>=10)pp(a/10);std::cout<<char('0'+a%10);}
W power(W a,int n){W r=1; while(n--)r*=a; return r;}
std::vector<U> primes;
constexpr U lo=101,hi=4363;
W floorH=3*power(10,32);
U last;
std::array<U,5> nodes={},prunedH={},prunedIndex={},prefix{};
U inverses=0,hits=0;
void run(int j,int at,W base,W sigma){
 ++nodes[j];
 int n=5-j;
 if((int)primes.size()-at<n)return;
 if(base*power(last,n)<=floorH){++prunedH[j];return;}
 U qmin=primes[at];
 if(sigma*power(qmin+1,n)+6<2*base*power(qmin,n)
    ||sigma*power(last+1,n)>=2*base*power(last,n)){
   ++prunedIndex[j];return;
 }
 if(j==4){
   ++inverses;
   if(2*base<=sigma)return;
   W d=2*base-sigma,v=sigma+6;
   if(v%d)return;
   W p=v/d;
   if(p<qmin || p>last || !std::binary_search(primes.begin()+at,primes.end(),U(p)))return;
   W H=base*p;
   if(H<=floorH)return;
   if(2*H-sigma*(p+1)!=6)std::abort();
   ++hits;std::cout<<"H ";pp(H);std::cout<<" by ";
   for(int k=0;k<4;++k)std::cout<<prefix[k]<<" ";
   std::cout<<U(p)<<"\n";
   return;
 }
 for(int i=at;i+n<=(int)primes.size();++i){
   U p=primes[i]; if(j==0&&p>211)break;
   prefix[j]=p;
   run(j+1,i+1,base*p,sigma*(p+1));
 }
}
int main(){
 for(U p=lo;p<=hi;p+=2){
   bool prime=true;
   for(U f=3;f*f<=p;f+=2)if(p%f==0){prime=false;break;}
   if(prime)primes.push_back(p);
 }
 last=primes.back();
 W cap=105*211;
 for(int k=1;k<=4;++k)cap*=primes[primes.size()-k];
 W s=power(13,14);
 if(cap>=12*power(13,16)+42 || cap*power(13,12)>floorH) return 2;
 std::cout<<"cap ";pp(cap);std::cout<<"; fixed exponent fourteen; "<<primes.size()<<" fresh primes\n";
 run(0,0,105*s,208*s-16);
 std::cout<<"nodes";for(auto a:nodes)std::cout<<" "<<a;
 std::cout<<"\nheight prunes";for(auto a:prunedH)std::cout<<" "<<a;
 std::cout<<"\nindex prunes";for(auto a:prunedIndex)std::cout<<" "<<a;
 std::cout<<"\ninverse tests "<<inverses<<" hits "<<hits<<"\n";
}
