#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
int main(int argc,char** argv) {
 uint32_t cap=argc>1 ? std::strtoul(argv[1],nullptr,10) : 3000001;
 std::vector<uint32_t> lpf(cap/2+1);
 for(uint32_t p=3;p<cap;p+=2)
  if(!lpf[p/2]) for(uint32_t m=p;m<cap;m+=2*p) if(!lpf[m/2]) lpf[m/2]=p;
 for(uint32_t r=3;r<cap;r+=2) {
  uint32_t z=r; uint64_t sigma=1,K=uint64_t(r)*r;
  while(z>1) {
   uint64_t p=lpf[z/2],w=1,s=1;
   do {z/=p;w*=p;s+=w;w*=p;s+=w;} while(z%p==0);
   sigma*=s;
  }
  if(sigma<2*K) {
   uint64_t D=2*K-sigma;
   if(K%D==0) std::cout<<r<<" "<<K<<" "<<D<<" "<<K/D<<" "<<sigma/D<<"\n";
  }
 }
}
