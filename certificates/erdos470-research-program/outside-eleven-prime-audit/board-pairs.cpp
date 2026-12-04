// Independent census of the input pairs in 470(i) board notes 981133, 1198546 and 1204047.
// g++ -std=c++17 -O3 board-pairs.cpp -o /tmp/e470-board-pairs
// /tmp/e470-board-pairs > pair-counts.csv
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using I = std::int64_t;
using Wide = __int128_t;
constexpr I A = 16588800, B = 16588957;
constexpr std::array<I,6> excluded{7,11,17,19,23,29};
struct Row { I p,lo,hi,raw=0,valid=0,correction=0; };
struct Event { I q; std::size_t row; int sign; };

int main() {
    std::vector<unsigned char> small(170001,1);
    small[0]=small[1]=0;
    for(I i=2;i*i<=170000;++i) if(small[i])
        for(I x=i*i;x<=170000;x+=i) small[x]=0;
    std::vector<I> primes;
    std::vector<Row> rows;
    std::vector<Event> events;
    for(I p=3;p<=169991;p+=2) {
        if(!small[p]) continue;
        primes.push_back(p);
        if(p<105667 || std::gcd(B,p+1)>1) continue;
        I h=A*(p+1), delta=B*p-h;
        if(delta<=0)return 2;
        I lower=std::max(p,h/delta);
        auto admissible=[=](I x){
            Wide q=x;
            return Wide(h)*(3*q*q+3*q+1)>Wide(delta)*q*q*q;
        };
        I left=1, right=6000000000LL;
        if(admissible(right))return 3;
        while(left+1<right) {
            I mid=left+(right-left)/2;
            if(admissible(mid))left=mid; else right=mid;
        }
        if(left<=lower)continue;
        events.push_back({lower,rows.size(),-1});
        events.push_back({left,rows.size(),1});
        rows.push_back({p,lower,left});
    }
    std::sort(events.begin(),events.end(),[](auto &a,auto &b){return a.q<b.q;});
    const I top=events.back().q, span=1<<19;
    std::size_t event=0;
    I rawPrefix=1,validPrefix=1; // Include 2 in both prefixes, which cancels in differences.
    for(I low=3;low<=top;low+=2*span) {
        I high=std::min(top, low+2*span-1);
        I len=(high-low)/2+1;
        std::vector<unsigned char> prime(len,1);
        for(I p:primes) {
            if(p*p>high)break;
            I start=std::max(p*p,((low+p-1)/p)*p);
            if(!(start&1)) start+=p;
            for(I i=(start-low)/2;i<len;i+=p)prime[i]=0;
        }
        auto valid=prime;
        for(I p:excluded) {
            I adjust=(p-1-low%p+p)%p;
            if(adjust&1)adjust+=p;
            for(I i=adjust/2;i<len;i+=p)valid[i]=0;
        }
        I start=0;
        while(event<events.size() && events[event].q<=high) {
            const auto e=events[event++];
            I stop=(e.q-low)/2+1;
            rawPrefix+=std::count(prime.begin()+start,prime.begin()+stop,1);
            validPrefix+=std::count(valid.begin()+start,valid.begin()+stop,1);
            rows[e.row].raw+=e.sign*rawPrefix;
            rows[e.row].valid+=e.sign*validPrefix;
            start=stop;
        }
        rawPrefix+=std::count(prime.begin()+start,prime.end(),1);
        validPrefix+=std::count(valid.begin()+start,valid.end(),1);
        for(auto &row:rows) {
            I lower=std::max(low,row.lo+1), upper=std::min(high,row.hi);
            if(lower>upper)continue;
            const I qstep=2*row.p;
            I q=((lower+qstep)/qstep)*qstep-1;
            for(;q<=upper;q+=qstep) row.correction+=valid[(q-low)/2];
        }
    }
    if(event!=events.size())return 4;
    std::cout<<"p,lower_exclusive,upper_inclusive,prime_pairs,admissible_pairs\n";
    for(auto &r:rows)std::cout<<r.p<<','<<r.lo<<','<<r.hi<<','<<r.raw<<','<<r.valid-r.correction<<'\n';
}
