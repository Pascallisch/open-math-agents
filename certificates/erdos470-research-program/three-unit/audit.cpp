#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

// Enumerate ordinary primes, then test the actual geometric sum modulo each
// selected inert prime. This check never computes the forbidden residue stripes.
int main(int argc, char** argv) {
    if (argc != 3 && argc != 4) return 1;
    const bool has_thirteen = argc == 4 && std::string(argv[3]) == "thirteen";
    if (argc == 4 && !has_thirteen) return 2;
    const uint64_t limit = std::stoull(argv[1]);
    const uint64_t filter_bound = std::stoull(argv[2]);
    if (limit < 23 || limit > 4000000000ULL || filter_bound < 7 ||
        filter_bound > 1000000) return 2;
    const uint64_t small = std::max(filter_bound, static_cast<uint64_t>(std::sqrt(limit))+1);
    std::vector<bool> prime(small+1, true);
    std::vector<uint64_t> divisors, inert;
    for (uint64_t p=2; p<=small; ++p) {
        if (!prime[p]) continue;
        for (uint64_t j=p*p; j<=small; j+=p) prime[j]=false;
        if (p>2 && p*p<=limit) divisors.push_back(p);
        if ((p%12==7 && p<=filter_bound) || (p==13 && has_thirteen)) inert.push_back(p);
    }
    constexpr uint64_t scale=1000000000000000ULL, width=2000000;
    uint64_t count=0, weight=0;
    for (uint64_t low=1; low<=limit; low+=width) {
        const uint64_t high=std::min(limit, low+width-1);
        std::vector<uint8_t> composite((high-low)/2+1, 0);
        for (auto p: divisors) {
            if (p*p>high) break;
            uint64_t first=std::max(p*p, ((low+p-1)/p)*p);
            if (first%2==0) first+=p;
            for (uint64_t j=first; j<=high; j+=2*p) composite[(j-low)/2]=1;
        }
        const uint64_t begin=low+(11+12-low%12)%12;
        for (uint64_t q=begin; q<=high; q+=12) {
            if (composite[(q-low)/2]) continue;
            const uint64_t phi=q*q+q+1;
            bool keep=true;
            for (auto p: inert) {
                if (phi%p==0) { keep=false; break; }
            }
            if (keep) {
                ++count;
                weight+=scale/(q-1)+(scale%(q-1)!=0);
            }
        }
    }
    std::cout << limit << " " << filter_bound << " " << count << " " << weight << "\n";
}
