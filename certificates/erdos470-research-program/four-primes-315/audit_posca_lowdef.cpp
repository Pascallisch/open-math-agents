#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using U=std::uint64_t;
int main(int argc,char**argv) {
  if(argc!=2)return 2;
  int limit=std::stoi(argv[1]), width=262144;
  std::vector<int> primes;
  for(int p=3;static_cast<U>(p)*p<=static_cast<U>(limit);p+=2) {
    bool ok=true;
    for(int q:primes) { if(q*q>p)break; if(p%q==0){ok=false;break;} }
    if(ok)primes.push_back(p);
  }
  U count=0,n1=0,n2=0;unsigned last=0;
  for(int start=1;start<=limit;start+=2*width) {
    int high=std::min(limit,start+2*width-2);int n=(high-start)/2+1;
    std::vector<unsigned> residual(n);
    std::vector<U> first(n,1),second(n,1);
    for(int i=0;i<n;++i)residual[i]=start+2*i;
    auto absorb=[&](int index,int prime){
      U geo1=1,geo2=1;
      do {residual[index]/=prime;geo1=geo1*prime+1;geo2=(geo2*prime+1)*prime+1;} while(residual[index]%prime==0);
      first[index]*=geo1; second[index]*=geo2;
    };
    for(int p:primes) {
      if(static_cast<U>(p)*p>static_cast<U>(high))break;
      int v=(start+p-1)/p;if(v%2==0)++v;
      for(int m=v*p;m<=high;m+=2*p)absorb((m-start)/2,p);
    }
    for(int i=0;i<n;++i) {
      U m=start+2*i,r=residual[i];if(r!=1){first[i]*=1+r;second[i]*=1+r+r*r;}
      auto test=[&](int power,U h,U s,U &hits){
        if(s<2*h&&2*h-s<=5){++hits;std::cout<<power<<" "<<m<<" "<<h<<" "<<s<<" "<<2*h-s<<"\n";}
      };
      test(1,m,first[i],n1);test(2,m*m,second[i],n2);++count;last=m;
    }
  }
  std::cout<<"odd roots "<<count<<" last "<<last<<" ordinary "<<n1<<" square "<<n2<<"\n";
}
