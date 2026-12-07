// Complete odd-multiple-of-105 raw-deficiency-18 census through 10^9.
// Smallest-prime-factor sieve for the odd quotient A/105.
#include <cstdint>
#include <iostream>
#include <vector>
using u32=std::uint32_t;
using u64=std::uint64_t;
int main() {
    constexpr u64 B=1000000000;
    constexpr u32 limit=B/105;
    std::vector<u32> smallest(limit/2+1);
    for(u32 p=3;p*p<=limit;p+=2)if(!smallest[p/2])
        for(u32 m=p*p;m<=limit;m+=2*p)if(!smallest[m/2])smallest[m/2]=p;
    u32 count=0;
    for(u32 m=1;m<=limit;m+=2){
        const u64 a=105ULL*m;
        if(a%9==0)continue; // Already closed central branch at D=18.
        ++count;
        u32 x=m;
        u64 sigma=1;
        for(u32 p:{3U,5U,7U}){
            u64 power=p, sig=1+p;
            while(x%p==0){x/=p;power*=p;sig+=power;}
            sigma*=sig;
        }
        while(x>1){
            u32 p=smallest[x/2]?smallest[x/2]:x;
            u64 power=1,sig=1;
            while(x%p==0){x/=p;power*=p;sig+=power;}
            sigma*=sig;
        }
        if(sigma+18==2*a)std::cout<<a<<" sigma "<<sigma<<'\n';
    }
    std::cout<<count<<" odd multiples of 105 with exact v3=1 checked through "<<B<<'\n';
}
