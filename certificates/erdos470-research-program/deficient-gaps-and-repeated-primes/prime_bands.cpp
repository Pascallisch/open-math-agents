#include <algorithm>
#include <cstdint>
#include <iostream>
#include <set>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
constexpr U unit = 1000000000000000ULL;
constexpr U threshold = 4096, analytic_square = 50000, analytic_both = 1<<23;
struct Interval { U a,b; };
int main() {
    std::vector<Interval> ranges;
    std::set<U> points;
    for(U a=threshold;a<analytic_both;) {
        U b=std::min<U>(analytic_both,a+a/128);
        if(a<analytic_square) b=std::min(b,analytic_square);
        ranges.push_back({a,b});
        points.insert(a/4);points.insert(b);
        if(a<analytic_square) {points.insert(a*a/4);points.insert(b*b);}
        a=b;
    }
    U last=*points.rbegin();
    std::vector<bool> small(65536,true);
    std::vector<U> primes;
    for(U r=3;r*r<=last;r+=2) if(small[r]) {
        primes.push_back(r);
        for(U j=r*r;j<small.size();j+=2*r)small[j]=false;
    }
    std::unordered_map<U,U> totals;
    auto next=points.begin(); U running=unit; // include prime 2
    constexpr U width=524288;
    std::vector<unsigned char> composite(width);
    for(U low=3;low<=last;low+=2*width) {
        U high=std::min(last,low+2*width-1);
        std::fill(composite.begin(),composite.end(),0);
        for(U r:primes) {
            if(r*r>high)break;
            U start=std::max(r*r,((low+r-1)/r)*r);
            if(start%2==0)start+=r;
            for(U pos=(start-low)/2;pos<width && low+2*pos<=high;pos+=r)composite[pos]=1;
        }
        for(U v=low;v<=high;v+=2) {
            while(next!=points.end() && *next<v) {totals[*next]=running;++next;}
            if(!composite[(v-low)/2])running+=(unit+v-2)/(v-1);
        }
    }
    while(next!=points.end()){totals[*next]=running;++next;}
    U maximum=0;
    for(auto [a,b]:ranges) {
        U first=totals[b]-totals[a/4];
        // When x=p²≥50000² both dyadic halves have lower endpoints ≥2^29
        // and ≥2^30 respectively. Two endpoint corrections sum to <2^-28.
        U second=a<analytic_square?totals[b*b]-totals[a*a/4]:
            ((2*unit+28)/29+(2*unit+29)/30+(unit+(1<<28)-1)/(1<<28));
        maximum=std::max(maximum,first+second);
        std::cout<<a<<" "<<b<<" "<<first<<" "<<second<<" "<<first+second<<"\n";
    }
    std::cout<<"maximum "<<maximum<<" scale "<<unit<<" last "<<last<<"\n";
    if(maximum>282*unit/1000)return 1;
}
