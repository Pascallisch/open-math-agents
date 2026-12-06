// Independent full odd-integer quotient scan of each printed wide window.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
using U=uint64_t; using W=__uint128_t;
constexpr U CAP=1'000'000'000;
U square_sigma(U m){
    W s=1;
    for(U p=3;p<=m/p;p+=2){
        if(m%p)continue;
        W z=1,w=1;
        do{m/=p;z*=p;w+=z;z*=p;w+=z;}while(m%p==0);
        s*=w;
    }
    if(m!=1)s*=1+W(m)+W(m)*m;
    assert(s==U(s));
    return U(s);
}
int main(){
    U m,p,windows=0,total=0,nt=0,open=0;
    while(std::cin>>m>>p){
        ++windows;
        assert(m%2&&m%5&&m%p&&m<=100000000&&p%2&&p%5&&p<=20000000);
        const U s=square_sigma(m),M=m*m;
        assert(s<2*M && W(2*M-s)*p>s);
        const W c0=W(2*M-s)*p-s,A=W(s)*(p+1);
        assert(c0==U(c0));
        const U c=c0,g=std::gcd(U(A%c),c);
        assert(6%g==0);
        const W a=A/g;
        const U b=c/g,e=6/g;
        assert(a>e);
        auto valid=[&](U q){return W(b)*q*q+e<a*(2*q+1);};
        W low=std::max(W(p+1),a/b+1);
        if(low>CAP||valid(CAP+1)){
            ++open;
            std::cout<<"OPEN wide_table "<<m<<' '<<p<<'\n';
            continue;
        }
        if(!valid(U(low))){
            std::cout<<"wide "<<m<<' '<<p<<" empty\n";
            continue;
        }
        U l=low,h=CAP+1;
        while(h-l>1){U t=l+(h-l)/2;if(valid(t))l=t;else h=t;}
        U lo=U(low)|1,hi=l,seen=0,divs=0;
        if(lo<=hi){
            W den=W(b)*lo-a,num=a*(lo+1)-e;
            for(U q=lo;q<=hi;q+=2,den+=2*W(b),num+=2*a){
                ++seen;
                if(num%den)continue;
                ++divs;
                std::cout<<"OPEN integral "<<m<<' '<<p<<' '<<q<<'\n';
            }
        }
        total+=seen;nt+=divs;
        std::cout<<"wide "<<m<<' '<<p<<" odd_interval "<<lo<<' '<<hi
                 <<" positions "<<seen<<" integral "<<divs<<'\n';
    }
    std::cout<<"TOTAL windows="<<windows<<" positions="<<total
             <<" integral="<<nt<<" open="<<open<<'\n';
    return open||nt;
}
