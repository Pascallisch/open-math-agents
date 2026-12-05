#include <iostream>
#include <cstdint>
#include <cmath>
#include <vector>
using U = std::uint64_t;
constexpr U scale=1000000000000000ULL;
int main() {
   const int limit=10000000;
   std::vector<int> spf(limit+1);
   for(int p=2; p<=limit; ++p) if(!spf[p])
       for(int n=p; n<=limit; n+=p) if(!spf[n]) spf[n]=p;
   std::vector<bool> quadratic(283);
   for(int i=1;i<283;i++) quadratic[i*i%283]=true;
   std::vector<U> f(limit+1);
   f[1]=scale;
   U G=0;
   for(int n=1;n<=limit;n++){
     if(n>1){
       int p=spf[n], k=n/p;
       if(3396%p && k%p){
          bool inert=p%3==1 && (quadratic[p%283] == (p%4==3));
          int v=inert?3:1;
          f[n]=f[k]*v/(p-v);
       }
     }
     G+=f[n];
     if(n<100 || n%1000==0 || (n&(n-1))==0)std::cout<<n<<" "<<G<<"\n";
   }
}
