// Separate pair-exclusion proof for squarefree, excess-ten odd weird multiples of three.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <gmpxx.h>

class Check {
public:
    Check() {
        std::array<bool, 12000> composite{};
        for (int n = 2; n*n < static_cast<int>(composite.size()); ++n) {
            if (composite[n]) continue;
            for (int j = n*n; j < static_cast<int>(composite.size()); j += n)
                composite[j] = true;
        }
        for (int n = 13; n < static_cast<int>(composite.size()); n += 6)
            if (!composite[n]) primes.push_back(n);
        omitted.assign(primes.size(), false);
        factors.resize(primes.size());
        for (size_t j = 0; j < primes.size(); ++j)
            for (size_t i = 0; i < j; ++i)
                if ((primes[j]+1) % primes[i] == 0) factors[j].push_back(i);
        mpz_ui_pow_ui(threshold.get_mpz_t(), 10, 572);
    }

    void verify() {
        ++nodes;
        mpz_class m = 1, sigma = 1;
        int count = 0;
        size_t first = 0, second = 0;
        bool conflict = false;
        for (size_t j = 0; j < primes.size(); ++j) {
            if (omitted[j]) continue;
            const int p = primes[j];
            ++count;
            m *= p;
            sigma *= p+1;
            if (!conflict)
                for (size_t i : factors[j])
                    if (!omitted[i]) {first=i; second=j; conflict=true; break;}
            if (count >= 180 && 3*m >= threshold && 2*sigma <= 3*m) {
                ++cutoffs;
                return;
            }
            if (count % 2 == 0 && 2*sigma > 3*m) {
                if (count > 180 && 3*m >= threshold) { ++cutoffs; return; }
                assert(conflict);
                // A feasible set omits at least one endpoint of this pair.
                omitted[second] = true;
                verify();
                omitted[second] = false;
                omitted[first] = true;
                verify();
                omitted[first] = false;
                return;
            }
        }
        throw std::logic_error("prime table ended before a justified cutoff");
    }
    std::uint64_t nodes = 0, cutoffs = 0;
private:
    mpz_class threshold;
    std::vector<int> primes;
    std::vector<bool> omitted;
    std::vector<std::vector<size_t>> factors;
};

int main() {
#ifdef NDEBUG
    return 2;
#endif
    Check proof;
    proof.verify();
    assert(proof.nodes == 2*proof.cutoffs-1);
    std::cout << "pair-exclusion nodes " << proof.nodes << " leaves " << proof.cutoffs
              << "\nAt least 182 cofactor primes; n > 10^572.\n";
}
