// Scan the odd squares h=y² for which (2h−1)/(2h−σ(h)) can be an integer q>1.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using U = std::uint64_t;

int main(int argc, char** argv) {
    const U limit = argc == 2 ? std::strtoull(argv[1], nullptr, 10) : 0;
    if (limit == 0 || limit > 100000000) return 2;
    const U root = static_cast<U>(std::sqrt(static_cast<double>(limit)));
    std::vector<U> primes;
    for (U p = 3; p <= root + 1; p += 2) {
        bool prime = true;
        for (U r : primes) {
            if (r*r > p) break;
            if (p % r == 0) { prime = false; break; }
        }
        if (prime) primes.push_back(p);
    }
    U examined = 0, deficient = 0, checksum = 0, hits = 0;
    for (U lo = 1; lo <= limit; lo += 250000) {
        U count = (std::min(limit,lo+249999)-lo)/2 + 1;
        std::vector<U> left(count), sums(count,1);
        for (U j = 0; j < count; ++j) left[j] = lo+2*j;
        U high = lo+2*(count-1);
        for (U p : primes) {
            if (p*p > high) break;
            U first = ((lo+p-1)/p)*p;
            if (!(first%2)) first += p;
            for (U y = first; y <= high; y += 2*p) {
                U j = (y-lo)/2;
                U block = 1;
                do {
                    left[j] /= p;
                    block = (block*p+1)*p+1;
                } while (left[j]%p == 0);
                sums[j] *= block;
            }
        }
        for (U j = 0; j < count; ++j) {
            U y = lo+2*j, h = y*y, p = left[j];
            U s = sums[j] * (p == 1 ? 1 : p*p+p+1);
            if ((y == 15 && s != 403) || (y == 591 && s != 507091)) return 3;
            ++examined;
            checksum = (checksum+s) % 1000000007;
            if (s >= 2*h) continue;
            ++deficient;
            U d = 2*h-s;
            if ((2*h-1) % d == 0 && (2*h-1)/d > 1) {
                ++hits;
                std::cout << "cofactor " << y << ' ' << s << ' ' << (2*h-1)/d << '\n';
            }
        }
    }
    std::cout << "limit " << limit << "\nodd_roots " << examined
              << "\ndeficient " << deficient << "\nsigma_checksum " << checksum
              << "\ninteger_quotients " << hits << '\n';
}
