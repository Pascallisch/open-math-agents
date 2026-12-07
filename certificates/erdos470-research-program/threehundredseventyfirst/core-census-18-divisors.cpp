// Independent quotient-divisor sieve; does not factor the candidate cores.
#include <cstdint>
#include <iostream>
#include <vector>
using u32=std::uint32_t;
using i64=std::int64_t;

int main(){
    constexpr u32 limit=1000000000UL/105;
    std::vector<u32> sig(limit/2+1);
    // Only quotients coprime to 3 ever occur in the requested entries.
    for(u32 d=1;d<=limit;d+=2)if(d%3)
        for(u32 m=d;m<=limit;m+=2*d)sig[m/2]+=d;
    u32 count=0;
    for(u32 m=1;m<=limit;m+=2)if(m%3){
        ++count;
        i64 s=192LL*sig[m/2];
        if(m%5==0)s-=160LL*sig[(m/5)/2];
        if(m%7==0)s-=168LL*sig[(m/7)/2];
        if(m%35==0)s+=140LL*sig[(m/35)/2];
        const i64 a=105LL*m;
        if(s+18==2*a)std::cout<<a<<" sigma "<<s<<'\n';
    }
    std::cout<<count<<" odd multiples of 105 with exact v3=1 checked through 1000000000\n";
}
