// Count primes at all interval endpoints in one pass of a segmented odd-only sieve.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <utility>
#include <vector>

int main() {
    using Long = std::int64_t;
    std::vector<std::pair<Long,Long>> groups;
    std::map<Long,Long> counts;
    Long lo, hi;
    while (std::cin >> lo >> hi) {
        groups.emplace_back(lo,hi);
        counts[lo-1]=counts[hi]=0;
    }
    if (groups.empty()) return 1;
    Long stop=counts.rbegin()->first;
    std::vector<Long> primes;
    for (Long p=3;p*p<=stop;p+=2) {
        bool prime=true;
        for (Long q : primes) {
            if (q*q>p) break;
            if (p%q==0) { prime=false; break; }
        }
        if (prime) primes.push_back(p);
    }
    const Long block=1<<18;
    auto cursor=counts.begin();
    Long total=1; // include prime two; each endpoint exceeds it
    for (Long bottom=3; bottom<=stop; bottom+=2*block) {
        Long length=std::min(block,(stop-bottom)/2+1);
        std::vector<unsigned char> bits(length,1);
        for (Long p : primes) {
            if (p*p>=bottom+2*length) break;
            Long first=std::max(p*p,((bottom+p-1)/p)*p);
            if ((first&1)==0) first+=p;
            for (Long i=(first-bottom)/2;i<length;i+=p) bits[i]=0;
        }
        Long start=0;
        while (cursor!=counts.end() && cursor->first<=bottom+2*length-1) {
            Long end=(cursor->first-bottom)/2+1;
            total+=std::count(bits.begin()+start,bits.begin()+end,1);
            start=end;
            cursor->second=total;
            ++cursor;
        }
        total+=std::count(bits.begin()+start,bits.end(),1);
    }
    if (cursor!=counts.end()) return 2;
    Long nonempty=0, population=0;
    for (auto [l,r]:groups) {
        Long n=counts[r]-counts[l-1];
        nonempty+=n!=0;
        population+=n;
    }
    std::cout<<"integer groups "<<groups.size()<<" prime-containing groups "<<nonempty
             <<" primitive linear cases "<<population<<" maximum endpoint "<<stop<<"\n";
}
