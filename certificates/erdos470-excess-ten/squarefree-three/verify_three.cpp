// Separate pair-exclusion proof for squarefree, excess-ten odd weird multiples of three.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>

class Check {
public:
    explicit Check(bool odd_powers) : all_odd(odd_powers), count_limit(odd_powers ? 136 : 180) {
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
        mpz_ui_pow_ui(threshold.get_mpz_t(), 10, all_odd ? 411 : 572);
    }

    void verify() {
        ++nodes;
        mpz_class radical = 1, numerator = 1, denominator = 1;
        int count = 0;
        size_t first = 0, second = 0;
        bool conflict = false;
        for (size_t j = 0; j < primes.size(); ++j) {
            if (omitted[j]) continue;
            const int p = primes[j];
            ++count;
            radical *= p;
            numerator *= (all_odd ? p : p+1);
            denominator *= (all_odd ? p-1 : p);
            if (!conflict)
                for (size_t i : factors[j])
                    if (!omitted[i]) {first=i; second=j; conflict=true; break;}
            if (count >= count_limit && 3*radical >= threshold && 2*numerator <= 3*denominator) {
                ++cutoffs;
                return;
            }
            if ((all_odd || count % 2 == 0) && 2*numerator > 3*denominator) {
                if (count > count_limit && 3*radical >= threshold) { ++cutoffs; return; }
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
    bool all_odd;
    int count_limit;
    mpz_class threshold;
    std::vector<int> primes;
    std::vector<bool> omitted;
    std::vector<std::vector<size_t>> factors;
};

int main(int argc, char** argv) {
#ifdef NDEBUG
    return 2;
#endif
    const bool all_odd = argc == 2 && std::string(argv[1]) == "--odd-powers";
    if (argc != 1 && !all_odd) return 2;
    Check proof(all_odd);
    proof.verify();
    assert(proof.nodes == 2*proof.cutoffs-1);
    std::cout << "pair-exclusion nodes " << proof.nodes << " leaves " << proof.cutoffs
              << (all_odd ? "\nAt least 137 cofactor primes; n > 10^411.\n"
                          : "\nAt least 182 cofactor primes; n > 10^572.\n");
}
