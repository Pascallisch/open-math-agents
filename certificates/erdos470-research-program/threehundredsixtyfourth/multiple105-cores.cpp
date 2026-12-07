// Complete deficiency-six census on positive odd multiples of 105.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

bool prime(uint64_t n) {
    if (n < 2 || (n % 2 == 0 && n != 2)) return false;
    for (uint64_t p=3; p*p<=n; p+=2) if (n%p==0) return false;
    return true;
}

int main(int argc, char** argv) {
    const uint64_t bound = argc>1 ? std::stoull(argv[1]) : 1000000000ULL;
    const uint64_t max_k = argc>2 ? std::stoull(argv[2]) : 60;
    if (bound > 1000000000ULL || max_k > 10000) throw std::runtime_error("unsupported input");
    const uint32_t limit = static_cast<uint32_t>(bound/105);
    // spf[m/2] is the smallest prime factor of odd m if m is composite.
    std::vector<uint32_t> spf(limit/2+1);
    for (uint32_t p=3; p*p<=limit; p+=2) if (!spf[p/2])
        for (uint32_t m=p*p; m<=limit; m+=2*p)
            if (!spf[m/2]) spf[m/2]=p;

    std::vector<uint64_t> cores;
    for (uint32_t m=1; m<=limit; m+=2) {
        uint32_t x=m;
        uint64_t s=1;
        for (const uint32_t p : {3U,5U,7U}) {
            uint64_t f=p, t=1+p;
            while (x%p==0) {x/=p; f*=p; t+=f;}
            s*=t;
        }
        while (x>1) {
            uint32_t p=spf[x/2] ? spf[x/2] : x;
            uint64_t f=1, t=1;
            do {x/=p; f*=p; t+=f;} while (x%p==0);
            s*=t;
        }
        if (s+6==210ULL*m) cores.push_back(105ULL*m);
    }
    std::cout << "bound " << bound << ", odd multiples " << (limit+1)/2
              << ", raw deficiency six";
    for (auto A : cores) std::cout << ' ' << A;
    std::cout << '\n';
    for (auto A : cores)
        for (uint32_t k=0; k<=max_k; k+=6) {
            std::vector<uint64_t> menu;
            for (uint64_t c : {0,4,6,10}) if (prime(A+k-2+c)) menu.push_back(A+k-2+c);
            if (menu.size()<3) continue;
            std::cout << "core " << A << " offset " << k << " primes";
            for (auto p : menu) std::cout << ' ' << p;
            std::cout << '\n';
        }
}
