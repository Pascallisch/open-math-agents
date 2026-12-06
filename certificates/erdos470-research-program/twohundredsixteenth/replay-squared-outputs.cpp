#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using i64 = std::int64_t;
using u64 = std::uint64_t;

u64 powmod(u64 a, u64 n, u64 p) {
    u64 x=1;
    while(n) {
        if(n&1) x=(__uint128_t)x*a%p;
        a=(__uint128_t)a*a%p;
        n>>=1;
    }
    return x;
}

int main() {
    constexpr int X=20'000'000,B=15991;
    std::vector<bool> is_prime(X+1,true);
    is_prime[0]=is_prime[1]=false;
    for(int p=2;p*p<=X;++p) if(is_prime[p])
        for(int n=p*p;n<=X;n+=p) is_prime[n]=false;
    std::vector<int> lengths;
    for(int m=3;m<=97;++m) if(is_prime[m]) lengths.push_back(m);
    i64 pairs=0,hits=0;
    // Work in F_l first, and lift or directly test only possible small bases.
    for(u64 l=317;l<=X;++l) if(is_prime[l]) {
        for(u64 m:lengths) if((l-1)%m==0) {
            ++pairs;
            u64 r=1;
            for(u64 a=2;r==1 && a<l;++a) r=powmod(a,(l-1)/m,l);
            if(r==1) return 2;
            for(u64 j=1,x=r;j<m;++j,x=x*r%l) {
                if(x>B) continue;
                const u64 p=l>B ? x : powmod(x,l,l*l);
                if(p<=B && p>2 && is_prime[p] && powmod(p,m,l*l)==1) {
                    ++hits;
                    std::cout<<l<<' '<<m<<' '<<p<<'\n';
                }
            }
        }
    }
    std::cout<<"pairs "<<pairs<<" hits "<<hits<<'\n';
}
