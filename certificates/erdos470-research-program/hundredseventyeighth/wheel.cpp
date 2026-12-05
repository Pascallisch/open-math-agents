#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>
int main(int argc,char**argv) {
  const int H=906465, m=105;
  const std::array<int,4> w={11,13,17,19};
  for(int i=1;i<argc;++i){
    int A=std::atoi(argv[i]);
    if(A<0||A%2||A>1000)return 1;
    const int Q=11*13*17*19;
    int least=std::numeric_limits<int>::max(),witness=-1,B=0;
    std::vector<int> ts;
    for(int t=-A;t<=1500;t+=2)if(std::gcd(t,H)==1)ts.push_back(t);
    for(int b=0;b<Q;++b){
      int n=0,S=0;
      for(int t:ts){
        if(std::any_of(w.begin(),w.end(),[&](int p){return (b+t)%p==0;}))continue;
        S+=t;B=std::max({B,std::abs(t),std::abs(t-1)});
        if(++n==m)break;
      }
      if(n!=m)return 2;
      if(S<least){least=S;witness=b;}
    }
    std::cout<<"A="<<A<<" wheel_cases="<<Q<<" min_sum="<<least<<" residue="<<witness
             <<" max_B="<<B<<"\n";
  }
}
