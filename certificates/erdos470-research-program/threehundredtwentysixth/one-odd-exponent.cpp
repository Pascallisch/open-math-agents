// Exact E=6, 5-free, odd m and one fresh odd-powered prime.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using U=uint64_t;using W=__uint128_t;
constexpr U MAX=100'000'000;
U powmod(U a,U e,U n){
    U b=1;
    for(;e;e>>=1,a=W(a)*a%n)if(e&1)b=W(b)*a%n;
    return b;
}
bool prime64(U n){
    if(n<2)return false;
    for(U p:{2,3,5,7,11,13,17,19,23,29,31,37})if(n%p==0)return n==p;
    U d=n-1,r=0;
    while(!(d&1)){d>>=1;++r;}
    for(U p:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}){
        p%=n;if(!p)continue;
        U x=powmod(p,d,n);
        if(x==1||x==n-1)continue;
        U j=1;for(;j<r;++j){x=W(x)*x%n;if(x==n-1)break;}
        if(j==r)return false;
    }
    return true;
}
int main(int argc,char**argv){
    const U limit=argc>1?std::stoull(argv[1]):MAX;
    assert(limit&&limit<=MAX);
    std::vector<uint32_t> spf(limit/2+1);
    for(U p=3;p*p<=limit;p+=2)if(!spf[p/2])
        for(U n=p*p;n<=limit;n+=2*p)if(!spf[n/2])spf[n/2]=p;
    U cores=0,linear=0,geometric=0,exactpowers=0,witness=0;
    for(U m=1;m<=limit;m+=2){
        if(m%5==0)continue;
        U t=m,s=1;
        while(t>1){
            U f=spf[t/2]?spf[t/2]:t;
            U x=1,g=1;
            do{t/=f;x*=f;g+=x;x*=f;g+=x;}while(t%f==0);
            s*=g;
        }
        const U M=m*m,T=2*M;
        if(s>=T||6%std::gcd(s,T))continue;
        const U d=T-s;
        ++cores;
        auto fresh=[&](U p){return p>=3&&p%2&&p%5&&m%p;};
        if(s>6&&(s-6)%d==0){
            const U p=(s-6)/d;
            if(fresh(p)){
                ++linear;
                if(prime64(p)){
                    assert(W(s)*(p+1)==W(T)*p+6);
                    ++witness;
                    std::cout<<"HIT "<<m<<' '<<p<<" 1\n";
                }
            }
        }
        const U p=T/d,l=T-d*p;
        if(!l||!fresh(p))continue;
        const U z=s+6*(p-1);
        if(z%l)continue;
        ++geometric;
        U X=z/l,Y=X,a=0;
        while(Y>1&&Y%p==0){Y/=p;++a;}
        if(Y!=1||a<3||a%2==0)continue;
        ++exactpowers;
        if(prime64(p)){
            const W g=W(X)+(X-1)/(p-1);
            assert(W(s)*g==W(T)*X+6);
            ++witness;
            std::cout<<"HIT "<<m<<' '<<p<<' '<<a<<'\n';
        }
    }
    std::cout<<"SUMMARY "<<limit<<" cores="<<cores<<" linear_integral_fresh="<<linear
             <<" geometric_integral_fresh="<<geometric<<" exact_odd_powers="<<exactpowers
             <<" hits="<<witness<<'\n';
    return witness!=0;
}
