// Independent C++ segmented factorization. Only the 8633/8064 problem.
// Usage: ./check-duet-cofactor inclusive_bound [threads]
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <numeric>
#include <thread>
#include <vector>
using U = uint64_t;
constexpr U A=8633,B=8064;
bool eligible(U n) {return n%3 && n%5 && n%7 && n%89 && n%97;}
int main(int argc,char **argv){
 if(argc<2||argc>3)return 1;
 const U maxn=std::stoull(argv[1]);
 const int threads=argc==3?std::stoi(argv[2]):1;
 if(maxn<1||maxn>10000000000ULL||threads<1||threads>12)return 2;
 std::vector<U> primes;
 for(U p=3;p*p<=maxn;p+=2){
   bool isp=true;
   for(U d:primes){if(d*d>p)break;if(p%d==0){isp=false;break;}}
   if(isp)primes.push_back(p);
 }
 constexpr U length=1<<18; 
 const U grids=((maxn+1)/2+length-1)/length;
 std::atomic<U> next{0};
 std::mutex m;
 struct Tot { U positives=0, coarse=0, allowed=0, singular=0; } sum;
 auto worker=[&](){
  Tot loc;
  std::vector<U> num(length), sig(length);
  while(true){
   const U j=next.fetch_add(1);
   if(j>=grids)break;
   const U lo=2*j*length+1;
   const U n=std::min(length,(maxn-lo)/2+1);
   const U hi=lo+2*(n-1);
   for(U i=0;i<n;i++){num[i]=lo+2*i;sig[i]=1;}
   for(U p:primes){
    if(p*p>hi)break;
    if(!eligible(p))continue; // such valuations are irrelevant for admissible n
    U first=(lo/p)*p;
    if(first<lo)first+=p;
    if(first%2==0)first+=p;
    for(U ix=(first-lo)/2;ix<n;ix+=p){
     auto &t=num[ix];
     U term=1,geom=1;
     do{t/=p;term*=p;geom+=term;}while(t%p==0);
     sig[ix]*=geom;
    }
   }
   for(U ix=0;ix<n;ix++){
    const U h=lo+2*ix;
    if(!eligible(h))continue;
    const U s=sig[ix]*(num[ix]>1?(num[ix]+1):1);
    const U Y=B*s;
    if(A*h<=Y)continue;
    const U d=A*h-Y;
    ++loc.positives;
    if(d==1){++loc.singular;continue;} // q=Ah composite here
    const U q=Y/d+1, f=Y%d;
    if(f==0 || ((d-1)%f)!=0)continue;
    const U t=(d-1)/f;
    if(t!=1 && (t<=q || t%q!=1))continue;
    // This differentiates our exact geometric test from Duet's preliminary bound.
    ++loc.coarse;
    U n0=h,P=1;
    for(U p:primes){
     if(p*p>n0)break;
     if(n0%p==0){P=p;do{n0/=p;}while(n0%p==0);}
    }
    P=std::max(P,n0);
    if(q<=P)continue;
    U z=1;
    while(z<t){
     const __uint128_t w=__uint128_t(z)*q+1;
     if(w>t){z=0;break;}
     z=U(w);
    }
    if(z==t){
     ++loc.allowed;
     std::lock_guard<std::mutex> g(m);
     std::cout<<"arithmetically consistent h="<<h<<" q="<<q<<" geom="<<t<<"\n";
    }
   }
  }
  std::lock_guard<std::mutex> g(m);
  sum.positives+=loc.positives;sum.coarse+=loc.coarse;
  sum.allowed+=loc.allowed;sum.singular+=loc.singular;
 };
 std::vector<std::thread> run;
 for(int j=0;j<threads;j++)run.emplace_back(worker);
 for(auto &w:run)w.join();
 std::cout<<"bound "<<maxn<<" deficient admissible "<<sum.positives
          <<" coarse "<<sum.coarse<<" exact-largest "<<sum.allowed<<" d=1 "<<sum.singular<<"\n";
}
