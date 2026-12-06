// Independent exhaustive exact excess-4,8 test for bounded m and all heights.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using u64=uint64_t;
using u128=__uint128_t;
u64 modpow(u64 a,u64 e,u64 m){
    u64 v=1;
    while(e){if(e&1)v=u128(v)*a%m;a=u128(a)*a%m;e>>=1;}
    return v;
}
bool isprime(u64 n){
    if(n<2)return false;
    for(u64 p: {2ull,3ull,5ull,7ull,11ull,13ull,17ull,19ull,23ull,29ull,31ull,37ull})
        if(n%p==0)return n==p;
    u64 d=n-1,t=0;while(!(d&1)){d>>=1;++t;}
    for(u64 a:{2ull,325ull,9375ull,28178ull,450775ull,9780504ull,1795265022ull}){
        if(a%n==0)continue;
        u64 x=modpow(a%n,d,n);
        if(x==1||x==n-1)continue;
        bool pass=false;
        for(u64 i=1;i<t;i++){x=u128(x)*x%n;if(x==n-1){pass=true;break;}}
        if(!pass)return false;
    }
    return true;
}
int main(int argc,char**argv){
    const int lim=argc>1?std::atoi(argv[1]):10000000;
    if(lim<1||lim>10000000)return 2;
    std::vector<int> spf((lim>>1)+1);
    for(int p=3;p<=lim/p;p+=2)if(spf[p>>1]==0)
        for(int j=p*p;j<=lim;j+=2*p)if(spf[j>>1]==0)spf[j>>1]=p;
    const bool control=argc>2&&std::atoi(argv[2])==400;
    std::vector<u64> targets;
    if(control)for(u64 E=4;E<=400;E+=4)targets.push_back(E);
    else targets={4,8};
    u64 odds=0,def=0,hits=0;
    std::vector<u64> one(targets.size()),rep(targets.size()),powhit(targets.size()),valid(targets.size());
    for(int m=1;m<=lim;m+=2){
        ++odds;
        u64 U=u64(m)*m,s=1;
        int n=m;
        while(n>1){
            int p=spf[n>>1]?spf[n>>1]:n;
            u64 ge=1,term=1;
            do{n/=p;term*=p;ge+=term;term*=p;ge+=term;}while(n%p==0);
            s*=ge;
        }
        if(s>=2*U)continue;
        ++def;
        u64 d=2*U-s;
        for(size_t j=0;j<targets.size();++j){
            u64 E=targets[j];
            if(s>E&&(s-E)%d==0){
                u64 p=(s-E)/d;
                if(p>1&&p%4==1&&m%p&&isprime(p)){
                    ++one[j];++hits;
                    std::cout<<"HIT E="<<E<<" m="<<m<<" p="<<p<<" a=1\n";
                }
            }
            u64 p=2*U/d,R=2*U%d;
            if(p<=1||p%4!=1||m%p==0||!R||(d+E)%R)continue;
            ++rep[j];
            u64 Q=1+(p-1)*((d+E)/R),q=Q;unsigned a=0;
            while(q%p==0){q/=p;++a;}
            if(q!=1)continue;
            ++powhit[j];
            if(a<5||a%4!=1)continue;
            if(isprime(p)){
                if(u128(R)*Q!=u128(s)+E*(p-1))return 3;
                ++valid[j];++hits;
                std::cout<<"HIT E="<<E<<" m="<<m<<" p="<<p<<" a="<<a<<"\n";
            }
        }
    }
    std::cout<<"odd_m="<<odds<<" deficient_squares="<<def<<" hits="<<hits<<"\n";
    for(size_t j=0;j<targets.size();++j)if(!control||one[j]||valid[j])std::cout<<"E="<<targets[j]<<" singleton_hits="<<one[j]<<" inverse_integer="<<rep[j]<<" prime_base_power_shape_before_primality_and_height="<<powhit[j]<<" high_hits="<<valid[j]<<"\n";
}
