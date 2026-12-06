#include <cstdint>
#include <iostream>
#include <vector>

constexpr int CUTOFF = 6578560;

int main() {
    // Independent modes: direct divisor accumulation and multiplicative SPF.
    std::vector<int> by_divisor((CUTOFF + 1) / 2);
    for (int d = 1; d < CUTOFF; d += 2)
        for (int m = d; m < CUTOFF; m += 2*d)
            by_divisor[m/2] += d;
    std::vector<int> spf((CUTOFF + 1) / 2);
    for (int p = 3; p*p < CUTOFF; p += 2) {
        if (spf[p/2]) continue;
        for (int m = p*p; m < CUTOFF; m += 2*p)
            if (!spf[m/2]) spf[m/2] = p;
    }
    std::vector<int> cores;
    for (int n = 1; n < CUTOFF; n += 2) {
        int t = n;
        int64_t sigma = 1;
        while (t > 1) {
            int p = spf[t/2] ? spf[t/2] : t;
            int64_t pow = 1, geometric = 1;
            do { t /= p; pow *= p; geometric += pow; } while (t % p == 0);
            sigma *= geometric;
        }
        if (sigma != by_divisor[n/2]) return 1;
        if (sigma == 2LL*n - 6) cores.push_back(n);
    }
    if (cores != std::vector<int>{7,15,315,1155}) return 2;
    std::cout << "Both divisor-sum methods: below " << CUTOFF << ", cores";
    for (int h : cores) std::cout << ' ' << h;
    std::cout << '\n';
}
