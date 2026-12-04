#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using Word=std::uint64_t;
using Big=__uint128_t;
constexpr Word H=146952546135759ULL,S=293904846080000ULL,end=8000000000ULL;
struct Table {
    Word mod;
    std::vector<Word> weight;
    Table(Word f) : mod(f),weight(f,H) {
        // Calculate inverses by direct permutations of the prime-power units.
        std::vector<Word> inv(f,0);
        for(Word x=1;x<f;++x)if(std::gcd(x,f)==1 && inv[x]==0){
            Word a=x,b=f;std::int64_t u=1,v=0;
            while(b){Word k=a/b;Word t=a%b;a=b;b=t;auto next=u-static_cast<std::int64_t>(k)*v;u=v;v=next;}
            Word value=u<0 ? f+u : u;inv[x]=value;inv[value]=x;
        }
        Word scale=(H/f)*inv[(H/f)%f];
        for(Word x=0;x<f;++x){
            Word unit=(x*x+x+1)%f;
            if(inv[x] && inv[unit])
                weight[x]=static_cast<Word>(Big(scale)*(x*inv[unit]%f)%H);
        }
    }
};
int main() {
    Table three(2187),seven(343),thirteen(28561),nineteen(6859);
    // The wheel includes all eligible primes and also tests composite bases.
    const Word wheel=2*3*5*7*11*13*17*19;
    std::vector<Word> offsets;
    for(Word x=1;x<wheel;++x){
        if(std::gcd(x,wheel)!=1 || x%3!=2)continue;
        if(std::gcd(x*x+x+1,Word(7*13*19))==1)offsets.push_back(x);
    }
    Word inspected=0,small=0,both=0;
    for(Word base=0;base<=end;base+=wheel)for(auto x:offsets){
        Word q=base+x;
        if(q<=1205257 || q>end)continue;
        ++inspected;
        Word z=(three.weight[q%2187]+seven.weight[q%343]+thirteen.weight[q%28561]+nineteen.weight[q%6859])%H;
        Big budget=Big(S/2)*std::min(Word(3600001),q)*std::min(Word(250669917),q)+q-1;
        for(Word t=z?z:H;Big(t)*q*q<=budget;t+=H) {
            ++small;
            Word pow2=static_cast<Word>(Big(q)*q%(2*S));
            if(Big(t)*pow2%(2*S)!=(q-1)%(2*S))continue;
            ++both;
            std::ofstream("largest-wheel-survivors.txt",std::ios::app)<<q<<" "<<t<<"\n";
        }
    }
    std::cout<<"q <= "<<end<<" wheel bases "<<inspected<<" bounded residues "<<small<<" both "<<both<<"\n";
}
