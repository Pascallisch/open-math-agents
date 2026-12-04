#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using wide = __uint128_t;
using word = std::uint64_t;

std::string decimal(wide value) {
    if (value < 10) return std::string(1, char('0' + value));
    return decimal(value / 10) + char('0' + value % 10);
}

word square_root(wide value) {
    word trial = static_cast<word>(std::sqrt(static_cast<long double>(value)));
    while (wide(trial) * trial > value) --trial;
    while (wide(trial + 1) * (trial + 1) <= value) ++trial;
    return trial;
}

wide sigma_square(word y) {
    wide result = 1;
    for (word d = 3; d <= y/d; d += 2) {
        if (y % d) continue;
        wide block = 1;
        do {
            y /= d;
            block = (block*d + 1)*d + 1;
        } while (y % d == 0);
        result *= block;
    }
    if (y > 1) result *= wide(y)*y + y + 1;
    return result;
}

int main(int argc, char** argv) {
    int last = argc > 1 ? std::atoi(argv[1]) : 100000000;
    if (last < 3 || last > 1000000000) return 2;
    std::vector<bool> composite(static_cast<std::size_t>(last)+1);
    for (int p = 2; p <= last/p; ++p) {
        if (!composite[p]) {
            for (std::int64_t j = std::int64_t(p)*p; j <= last; j += p)
                composite[j] = true;
        }
    }
    // For 2q<E<=250, q<=123. Sieve the exact divisor sums of every possible odd cofactor.
    constexpr word small_limit = 123ULL * 123 * 123;
    std::vector<word> sums(small_limit + 1);
    for (word d = 1; d <= small_limit; d += 2)
        for (word j = d; j <= small_limit; j += 2*d) sums[j] += d;
    // Positive full-equation control beyond the requested upper excess.
    if (156 * sums[63] != 2*125*63 + 474 || sigma_square(9) != 121) return 3;
    constexpr unsigned modulus = 64*3*5*7*11;
    std::vector<bool> doubled_squares(modulus);
    for (word y = 1; y < modulus; y += 2)
        doubled_squares[(2*y*y) % modulus] = true;
    std::vector<std::vector<unsigned>> allowed(modulus);
    for (word r = 1; r < modulus; r += 2) {
        word f = ((r*r % modulus*r) + r*r + r + 1) % modulus;
        for (unsigned excess = 2; excess <= 250; excess += 8) {
            word residue = (f + modulus - excess*r % modulus) % modulus;
            if (doubled_squares[residue]) allowed[r].push_back(excess);
        }
    }

    word primes = 0, small_hits = 0, curve_points = 0, full_hits = 0;
    for (word p = 3; p <= static_cast<word>(last); p += 2) {
        if (composite[p]) continue;
        ++primes;
        wide cube = wide(p)*p*p, sum = cube + p*p + p + 1;
        if (2*p < 250) {
            for (word h = 1; h <= cube; h += 2) {
                if (h % p == 0) continue;
                wide twice_n = 2*cube*h;
                wide sigma_n = sum*sums[h];
                if (sigma_n > twice_n+2*p && sigma_n <= twice_n+250) {
                    std::cout << "small_hit " << p << ' ' << h << ' ' << decimal(sigma_n-twice_n) << '\n';
                    ++small_hits;
                }
            }
        }
        for (unsigned excess : allowed[p % modulus]) {
            if (excess > 2*p) continue;
            wide twice_h = sum - wide(excess)*p;
            if (twice_h % 2) continue;
            word y = square_root(twice_h / 2);
            if (wide(2)*y*y != twice_h || !(y%2) || y%p == 0 || wide(y)*y > cube) continue;
            wide sigma_h = sigma_square(y);
            std::cout << "point " << p << ' ' << excess << ' ' << y << ' ' << decimal(sigma_h) << '\n';
            ++curve_points;
            if (sigma_h + wide(excess)*(p-1) == cube) {
                std::cout << "curve_hit " << p << ' ' << excess << ' ' << y << '\n';
                ++full_hits;
            }
        }
    }
    std::cout << "endpoint " << last << "\nodd_primes " << primes << "\nsmall_hits " << small_hits
              << "\ncurve_points " << curve_points << "\ncurve_hits " << full_hits << '\n';
}
