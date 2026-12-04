// Exact integer selection of B and q=kB-1 from a squarefree pair n and any odd y.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using u64=uint64_t;
using u128=__uint128_t;

u64 mul(u64 a,u64 b,u64 m){return (u128)a*b%m;}
u64 power(u64 x,u64 d,u64 m){
    u64 a=1;
    while(d){
        if(d&1)a=mul(a,x,m);
        x=mul(x,x,m);
        d>>=1;
    }
    return a;
}
bool prime(u64 n){
    if(n<2)return false;
    for(u64 p:{2,3,5,7,11,13,17,19,23,29,31,37}){
        if(n%p==0)return n==p;
    }
    u64 d=n-1,s=0;
    while(!(d&1)){d>>=1;++s;}
    for(u64 a:{2,325,9375,28178,450775,9780504,1795265022}){
        if(a%n==0)continue;
        u64 v=power(a%n,d,n);
        if(v==1 || v==n-1)continue;
        u64 i=1;
        while(i<s && v!=n-1){v=mul(v,v,n);++i;}
        if(v!=n-1)return false;
    }
    return true;
}
struct Kernel{
    u64 r,t,n,s;
    std::vector<u64> ks;
    u64 tested=0,integral=0,prime_pairs=0;
};

int main(int argc,char**argv){
    if(argc!=4)return 1;
    uint32_t top=std::stoul(argv[1]);
    u64 prime_top=std::stoull(argv[2]);
    std::ofstream out(argv[3]);
    std::vector<Kernel> kernels;
    for(u64 r=3;r<prime_top;r+=2)if(prime(r))
      for(u64 t=r+2;t<=prime_top;t+=2)if(prime(t)){
        u64 n=r*t;
        Kernel o{r,t,n,(r+1)*(t+1),{}};
        u64 binary=(n-1)&-(n-1), odd=(n-1)/binary;
        for(u64 j=1;j<=odd;++j)if(odd%j==0)o.ks.push_back(binary*j);
        kernels.push_back(o);
      }
    const uint32_t block=1<<17;
    for(uint32_t lo=1;lo<=top;lo+=2*block){
        uint32_t size=std::min(block,(top-lo)/2+1);
        std::vector<uint32_t> rem(size);
        std::vector<u64> sig(size,1);
        for(uint32_t i=0;i<size;++i)rem[i]=lo+2*i;
        uint32_t hi=lo+2*(size-1);
        for(u64 p=3;p*p<=hi;p+=2){
            if(!prime(p))continue;
            u64 start=lo+(p-lo%p)%p;
            if(!(start&1))start+=p;
            for(u64 x=start;x<=hi;x+=2*p){
                uint32_t i=(x-lo)/2;u64 sigma=1,powerp=1;
                while(rem[i]%p==0){rem[i]/=p;powerp*=p;sigma+=powerp;}
                sig[i]*=sigma;
            }
        }
        for(uint32_t i=0;i<size;++i){
            u64 y=lo+2*i, sy=sig[i];
            if(rem[i]>1)sy*=1+rem[i];
            u64 g=std::gcd(y,sy),v=y/g,u=sy/g;
            for(auto &o:kernels){
                if(y%o.r==0 || y%o.t==0)continue;
                ++o.tested;
                if(2*o.n*v<=o.s*u)continue;
                u64 d=2*o.n*v-o.s*u;
                if(d>(2*o.n+2*o.n/o.ks.front())*o.s)continue;
                for(u64 k:o.ks){
                    u64 A=2*o.n+2*(o.n-1)/k;
                    if((A*v)%d)continue;
                    u64 B=(A*v)/d-1;
                    if(B<3 || !(B&1))continue;
                    ++o.integral;
                    u64 q=k*B-1;
                    if(!prime(B)||!prime(q)||B==q)continue;
                    if(o.n%B==0||o.n%q==0||y%B==0||y%q==0)continue;
                    ++o.prime_pairs;
                    out<<o.r<<' '<<o.t<<' '<<k<<' '<<y<<' '<<sy<<' '<<B<<' '<<q<<'\n';
                }
            }
        }
    }
    for(const auto&o:kernels)std::cout<<o.n<<' '<<o.ks.size()<<' '<<o.tested<<' '<<o.integral<<' '<<o.prime_pairs<<'\n';
}
