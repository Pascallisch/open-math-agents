// Use σ(y²)=sum_{d|y} d ψ(d), where ψ is the Dedekind psi function.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

int main(int argc, char** argv) {
    using U = std::uint64_t;
    const U limit = argc == 2 ? std::strtoull(argv[1],nullptr,10) : 0;
    if (!limit || limit > 100000000) return 2;
    U count = (limit+1)/2;
    std::vector<std::uint32_t> psi(count);
    for (U i = 0; i < count; ++i) psi[i] = static_cast<std::uint32_t>(2*i+1);
    for (U p = 3; p <= limit; p += 2) {
        if (psi[p/2] != p) continue;
        for (U i = p/2; i < count; i += p) psi[i] += static_cast<std::uint32_t>(psi[i]/p);
    }
    std::vector<U> sigma(count,1);
    for (U i = 1; i < count; ++i) {
        U d = 2*i+1;
        U summand = d*psi[i];
        for (U j = i; j < count; j += d) sigma[j] += summand;
    }
    U checksum=0, deficient=0, candidates=0;
    for (U j = 0; j < count; ++j) {
        U y = 2*j+1, twice_square = 2*y*y;
        U sum = sigma[j];
        if ((y == 15 && sum != 403) || (y == 591 && sum != 507091)) return 3;
        checksum = (checksum+sum) % 1000000007;
        if (sum >= twice_square) continue;
        ++deficient;
        U deficiency = twice_square-sum;
        U q = (twice_square-1)/deficiency;
        if (q > 1 && q*deficiency == twice_square-1) {
            ++candidates;
            std::cout << "cofactor " << y << ' ' << sum << ' ' << q << '\n';
        }
    }
    std::cout << "limit " << limit << "\nodd_roots " << count
              << "\ndeficient " << deficient << "\nsigma_checksum " << checksum
              << "\ninteger_quotients " << candidates << '\n';
}
