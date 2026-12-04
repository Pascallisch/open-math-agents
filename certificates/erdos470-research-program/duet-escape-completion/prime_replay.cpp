// Exhaustive independent replay at every actual prime and first crossing.
// Uses actual divisors for greedy omissions and a reserved exact subset bitset.
#include <algorithm>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using Z=std::int64_t;
constexpr int limit=168164;
constexpr int budget=65535;

std::vector<Z> make_seed(Z c) {
    std::vector<Z> values;
    for(int d=1; d<=c; ++d) if(c%d==0) values.push_back(d);
    return values;
}

int main() {
    std::vector<bool> isp(limit,true);
    isp[0]=isp[1]=false;
    for(int p=2;p*p<limit;++p) if(isp[p])
        for(int j=p*p;j<limit;j+=p) isp[j]=false;
    std::vector<Z> primes;
    for(int p=2;p<limit;++p) if(isp[p]) primes.push_back(p);
    Z c,first=0,rescued=0,unknown=0;
    int k;
    while(std::cin>>c>>k) {
        Z h=c,last=0;
        auto all=make_seed(c);
        for(int j=0;j<k;++j) {
            std::cin>>last;
            auto n=all.size();
            for(std::size_t i=0;i<n;++i) all.push_back(all[i]*last);
            h*=last;
        }
        std::sort(all.rbegin(),all.rend());
        Z S=std::accumulate(all.begin(),all.end(),Z(0));
        Z deficit=2*h-S;
        if(deficit<=0 || (S-1)/deficit>=limit) return 2;
        const auto mid=std::find_if(all.begin(),all.end(),[](Z n){return n<=1500;});
        std::bitset<budget+1> low(1);
        for(auto d=mid;d!=all.end();++d) low|=low<<*d;
        auto certify=[&](Z goal,Z reserve){
            if(goal<0) return false;
            for(auto it=all.begin();it!=mid;++it) if(*it<=goal-reserve) goal-=*it;
            return goal<=budget && low[goal];
        };
        for(auto it=std::upper_bound(primes.begin(),primes.end(),last);
            it!=primes.end() && *it<=(S-1)/deficit;++it) {
            Z p=*it,e=S-deficit*p;
            ++first;
            if(certify(e,0)||certify(S-e,0)) continue;
            ++rescued;
            bool ok=false;
            for(Z y:all) {
                if(y==h || y>e/p) continue;
                // Use precisely one divisor p*y and the independently partitioned h row.
                Z v=e-p*y;
                if(certify(v,0)||certify(S-v,0)||certify(v,100)) {ok=true;break;}
            }
            if(!ok) {
                for(Z reserve: {Z(10),Z(100),Z(1000)}) {
                    if(certify(e,reserve)||certify(S-e,reserve)) {ok=true;break;}
                }
            }
            if(!ok) {++unknown;if(unknown<=12) std::cout<<"open "<<h<<" "<<p<<" "<<e<<"\n";}
        }
    }
    std::cout<<"abundant singletons "<<first<<", second pass "<<rescued<<", uncovered "<<unknown<<"\n";
    return unknown!=0;
}
