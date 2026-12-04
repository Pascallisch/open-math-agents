#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using U=std::uint64_t;
using Wide=__uint128_t;
constexpr U H=146952546135759ULL, S=293904846080000ULL, R=3600000, P=250669916;
constexpr U limit=10000000000ULL;
U inverse(U a,U n) {
    std::int64_t x=0,y=1;
    U r=n,s=a;
    while(s) { U k=r/s, t=r%s;r=s;s=t;auto z=x-static_cast<std::int64_t>(k)*y;x=y;y=z; }
    if(r!=1)throw std::runtime_error("nonunit");
    return x<0 ? n+x : x;
}
int main(){
    const U m=2*S;
    std::vector<U> mods={4096,625,41,181,30941};
    std::vector<std::vector<U>> table;
    for(auto f:mods){
        auto basis=Wide(m/f)*inverse((m/f)%f,f);
        table.emplace_back(f,0);
        for(U t=1;t<f;++t)if(std::gcd(t,f)==1){
            auto inv=inverse(t,f);
            auto z=(((t-1)*inv)%f)*inv%f;
            table.back()[t]=static_cast<U>(basis*z%m);
        }
    }
    // Represent the odd integers start, start+2, ..., within each block.
    std::vector<U> trial;
    for(U p=3;p*p<=limit;p+=2){
        bool prime=true;
        for(auto d:trial){if(d*d>p)break;if(p%d==0){prime=false;break;}}
        if(prime)trial.push_back(p);
    }
    U prime_count=0, residue_count=0, both=0;
    constexpr U block=1<<19;
    for(U start=1205259;start<=limit;start+=2*block) {
        U n=std::min(block,(limit-start)/2+1);
        std::vector<unsigned char> sieve(n,1);
        for(auto p:trial){
            if(p*p>start+2*(n-1))break;
            U first=std::max(p*p,((start+p-1)/p)*p);
            if(!(first&1))first+=p;
            for(U j=(first-start)/2;j<n;j+=p)sieve[j]=0;
        }
        for(U j=0;j<n;++j)if(sieve[j]){
            U q=start+2*j;
            if(q%3!=2)continue;
            ++prime_count;
            U z=table[0][q%4096]+table[1][q%625]+table[2][q%41]+table[3][q%181]+table[4][q%30941];
            z%=m;
            if(z==0)continue;
            Wide bound=Wide(S)*std::min(q,R+1)*std::min(q,P+1)/2+q-1;
            // Compare by division to keep the 64-bit and wide arithmetic exact.
            if(Wide(q)*q>bound/z)continue;
            ++residue_count;
            U e=static_cast<U>((Wide(q)*q+q+1)%H);
            if(Wide(z)*e%H!=q%H)continue;
            ++both;
            std::ofstream("largest-low-survivors.txt",std::ios::app)<<q<<" "<<z<<"\n";
        }
    }
    std::cout<<"q <= "<<limit<<" primes 2 modulo 3 "<<prime_count
             <<" within z bound "<<residue_count<<" both congruences "<<both<<std::endl;
}
