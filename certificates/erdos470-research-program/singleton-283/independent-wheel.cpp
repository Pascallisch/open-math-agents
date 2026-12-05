#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using u64 = std::uint64_t;
using wide = __uint128_t;
constexpr u64 unit = 10000000000000000ULL;
u64 upper(wide a, u64 b) { return (a+b-1)/b; }
int legendre(int a, int p) {
    int y=1;
    for (int e=(p-1)/2; e; e/=2) {
        if (e%2) y=y*a%p;
        a=a*a%p;
    }
    return y==p-1 ? -1 : y;
}
int main() {
    constexpr int X=10000000;
    std::vector<bool> composite(X+1);
    for(int i=2; i*i<=X; ++i) if(!composite[i])
        for(int j=i*i; j<=X; j+=i) composite[j]=true;
    std::vector<int> inert;
    for (int l=7; l<10000; ++l)
        if(!composite[l] && l%3==1 && legendre(283%l,l)==-1) inert.push_back(l);
    u64 index=upper(284*(wide)unit,283);
    int count=0;
    for(int q=7;q<=X;++q) {
        if(composite[q]||q%3!=2||q==71) continue;
        u64 square=q*(u64)q, F=square+q+1;
        int jacobi=legendre(F%283,283);
        if(F%4==3) jacobi=-jacobi;
        if(jacobi!=1) continue;
        bool ok=true;
        for(int l:inert) if(F%l==0) {ok=false; break;}
        if(!ok) continue;
        count++;
        index=upper((wide)index*F,square);
    }
    u64 factor=upper((wide)unit*((u64)X*X+X+1),(u64)X*X);
    auto bound=[&](int k){
        u64 u=index,v=factor;
        for(;k;k/=2) {
            if(k%2) u=upper((wide)u*v,unit);
            v=upper((wide)v*v,unit);
        }
        return u;
    };
    int lo=0,hi=X;
    while(hi-lo>1) {
        int mid=std::midpoint(lo,hi);
        if(bound(mid)<=2*unit) lo=mid; else hi=mid;
    }
    std::cout<<"count "<<count<<", index upper "<<index<<"/"<<unit
             <<", last excluded count "<<lo<<", bound "<<bound(lo)<<"/"<<unit<<"\n";
}
