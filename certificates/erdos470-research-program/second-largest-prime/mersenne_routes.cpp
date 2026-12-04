// Exhaust every completion of a fixed odd cofactor H<=5,000,000 by any
// number of distinct fresh first-power Mersenne primes at sigma(N)=2N+2.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using U = std::uint64_t;
using W = __uint128_t;
constexpr unsigned limit = 5000000;
struct Stats { U visited=0, terminal=0, extended=0, hits=0; };
bool mprime(unsigned j){
    if(j < 2 || j > 26) return false;
    unsigned p=(1u<<j)-1;
    for(unsigned d=2;d*d<=p;++d) if(p%d==0)return false;
    return true;
}
unsigned valuation(W v){
    assert(v);
    unsigned t=0;
    for(;!(v&1);v>>=1)++t;
    return t;
}
void trace(W h,W sigma,U odd_sigma,unsigned previous,Stats& stats){
    for(;;){
        ++stats.visited;
        if(sigma>=2*h){
            if(sigma==2*h+2)++stats.hits;
            return;
        }
        W d=2*h-sigma;
        if((2*h-2)%d==0){
            W z=(2*h-2)/d;
            if(z>2 && !(z&(z-1))){
                unsigned j=valuation(z);
                if(j>previous && mprime(j) && z-1<odd_sigma && h%(z-1)){
                    ++stats.terminal;
                    ++stats.hits;
                }
            }
        }
        if(h==1)return;
        unsigned j=valuation(h%4==1?h-1:h+1);
        if(j<=previous || !mprime(j))return;
        U z=U(1)<<j,q=z-1;
        if(q>=odd_sigma || h%q==0 || d*z<=2*h)return;
        ++stats.extended;
        h*=q; sigma*=z; previous=j;
    }
}
int main(){
    std::vector<unsigned> sig(limit/2+1);
    for(unsigned d=1;d<=limit;d+=2)
        for(unsigned n=d;n<=limit;n+=2*d)sig[n/2]+=d;
    // Actual non-Mersenne core inputs can contain Mersenne primes which are
    // not in the chosen fresh tail. Testing every H is a stronger enumeration.
    Stats stats;
    unsigned max_sigma=0;
    for(unsigned h=1;h<=limit;h+=2){
        unsigned s=sig[h/2];
        if(s>max_sigma)max_sigma=s;
        U odd=s>>valuation(s);
        if(odd==1)continue;
        trace(h,s,odd,0,stats);
    }
    assert(max_sigma<(1u<<26));
    // Planted two-prime path. Prescribe the sigma input so the desired
    // affine equation holds. No claim that this is an arithmetic sigma.
    bool controlled=false;
    for(unsigned h=3;h<10000 && !controlled;h+=2){
        constexpr unsigned m=7*31;
        if(std::gcd(h,m)>1 || (2*h*m+2)%256)continue;
        unsigned s=(2*h*m+2)/256, odd=s>>valuation(s);
        if(odd<=31)continue;
        Stats planted;
        trace(h,s,odd,0,planted);
        assert(planted.hits==1 && planted.extended>=1);
        std::cout<<"planted H "<<h<<" sigma input "<<s<<" hits "<<planted.hits<<"\n";
        controlled=true;
    }
    assert(controlled);
    std::cout<<"all odd H <= "<<limit<<"; maximal sigma "<<max_sigma<<"; prefix visits "<<stats.visited
             <<"; nonterminal edges "<<stats.extended<<"; E=2 hits "<<stats.hits<<"\n";
    return stats.hits?1:0;
}
