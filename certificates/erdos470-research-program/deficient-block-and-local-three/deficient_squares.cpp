#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

// Independently factor each candidate root in short segments. The published
// comparison range is fixed to keep every product within uint64_t.
int main() {
    using U = std::uint64_t;
    constexpr U limit = 100000000;
    constexpr U batch = 1 << 15;
    std::vector<U> primes;
    for (U p = 3; p * p <= limit; p += 2) {
        bool prime = true;
        for (U q : primes) {
            if (q * q > p) break;
            if (p % q == 0) { prime = false; break; }
        }
        if (prime) primes.push_back(p);
    }
    U tested = 0, hits = 0;
    for (U low = 1; low <= limit; low += 2 * batch) {
        U count = std::min(batch, (limit - low) / 2 + 1);
        U high = low + 2 * (count - 1);
        std::vector<U> remainder(count), sigma(count, 1);
        for (U i = 0; i < count; ++i) remainder[i] = low + 2*i;
        for (U p : primes) {
            if (p*p > high) break;
            U multiple = ((low + p - 1) / p) * p;
            if (multiple % 2 == 0) multiple += p;
            for (U i = (multiple - low) / 2; i < count; i += p) {
                U factor = 1;
                do {
                    remainder[i] /= p;
                    factor = factor * p * p + p + 1;
                } while (remainder[i] % p == 0);
                sigma[i] *= factor;
            }
        }
        for (U i = 0; i < count; ++i) {
            U r = remainder[i];
            if (r > 1) sigma[i] *= 1+r+r*r;
            U root = low+2*i, y = root*root;
            if (sigma[i] < 2*y && y % (2*y-sigma[i]) == 0) {
                ++hits;
                std::cout << root << " " << y << " " << 2*y-sigma[i] << "\n";
            }
        }
        tested += count;
    }
    std::cout << "roots " << tested << " hits " << hits << "\n";
}
