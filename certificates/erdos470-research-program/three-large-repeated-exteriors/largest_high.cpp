#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using U=std::uint64_t;
using W=__uint128_t;
constexpr U H=146952546135759ULL, S=293904846080000ULL, R=3600000, P=250669916;
constexpr U cut=10000000000ULL, cap=364158788041069ULL;
U inv(U a,U n) {
    std::int64_t j=0,k=1; U u=n,v=a;
    while(v){U quot=u/v,t=u%v;u=v;v=t;auto h=j-static_cast<std::int64_t>(quot)*k;j=k;k=h;}
    if(u!=1)throw std::runtime_error("nonunit");return j<0 ? n+j : j;
}
struct Roots {
    U m;
    std::vector<std::vector<U>> values;
    Roots(U f,bool body): m(f),values(f) {
        const U period=body ? H : 2*S;
        const W weight=W(period/f)*inv((period/f)%f,f);
        for(U x=0;x<f;++x) {
            if(std::gcd(x,f)!=1)continue;
            U denominator=body?(x*x+x+1)%f:x*x%f;
            if(std::gcd(denominator,f)!=1)continue;
            U y=((body?x:x+f-1)*inv(denominator,f))%f;
            values[y].push_back(static_cast<U>(weight*x%period));
        }
    }
    const std::vector<U>& at(U z)const {return values[z%m];}
};
int main(){
    W bound=W(S)*(R+1)*(P+1)/2;
    if(W(cap)*(cap+1)<=bound || (cut<2))return 2;
    U last=static_cast<U>(bound/(W(cut)*cut))+1;
    const std::array<Roots,4> body={Roots(2187,true),Roots(343,true),Roots(28561,true),Roots(6859,true)};
    const std::array<Roots,5> output={Roots(625,false),Roots(41,false),Roots(181,false),Roots(30941,false),Roots(4096,false)};
    U tested=0, intersections=0, both=0;
    for(U z=2;z<=last;z+=6){
        ++tested;
        if(body[0].at(z).empty() || body[1].at(z).empty() || body[2].at(z).empty() || body[3].at(z).empty())continue;
        bool possible=true;
        for(const auto& t:output)if(t.at(z).empty()){possible=false;break;}
        if(!possible)continue;
        ++intersections;
        for(U a:body[0].at(z))for(U b:body[1].at(z))
          for(U c:body[2].at(z))for(U d:body[3].at(z)) {
            U base=(a+b+c+d)%H;
            for(U q=base;q<=cap;q+=H){
                if(q<=cut || q%3!=2 || q%2==0)continue;
                const U m=2*S, sq=static_cast<U>(W(q)*q%m);
                if(W(sq)*z%m!=(q-1)%m)continue;
                if(W(q)*q>(bound+q-1)/z)continue;
                ++both;
                std::ofstream("largest-high-survivors.txt",std::ios::app)<<q<<" "<<z<<"\n";
            }
          }
    }
    std::cout<<"z <= "<<last<<" tested classes 2 modulo 6 "<<tested
             <<" locally soluble "<<intersections<<" both congruences and size "<<both<<"\n";
}
