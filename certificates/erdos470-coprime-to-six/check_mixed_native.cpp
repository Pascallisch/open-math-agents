// Check E = 10 for m*p*q^2*r and m*p*q*r^2 with prime p < q < r.
// Build with g++ -O3 -std=c++17 check_mixed_native.cpp -o check_mixed_native.
#include <algorithm>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

using Word = std::uint64_t;
using Wide = unsigned __int128;
constexpr Word seed = 139013220150805ULL;
constexpr Word seed_sigma = 278026164633600ULL;
constexpr Word seed_deficit = 2 * seed - seed_sigma;
constexpr Word first_supported = 1010000;
constexpr Word end_supported = 1300000;

struct MiddlePrime {
    std::uint32_t value;
    bool single;
    bool squared;
};

struct Counts {
    Word first_primes = 0;
    Word range_width = 0;
    Word admissible_pairs = 0;
    Word middle_squared = 0;
    Word last_squared = 0;
    Word hits = 0;
};

Word endpoint(std::string_view text) {
    Word n = 0;
    auto result = std::from_chars(text.data(), text.data() + text.size(), n);
    if (result.ec != std::errc() || result.ptr != text.data() + text.size()) {
        throw std::invalid_argument("invalid integer endpoint");
    }
    return n;
}

std::string decimal(Wide n) {
    std::string digits;
    do {
        digits.push_back(static_cast<char>('0' + n % 10));
        n /= 10;
    } while (n);
    std::reverse(digits.begin(), digits.end());
    return digits;
}

std::vector<bool> sieve(Word limit) {
    std::vector<bool> prime(limit + 1, true);
    prime[0] = prime[1] = false;
    for (Word d = 2; d * d <= limit; ++d) {
        if (prime[d]) {
            for (Word j = d * d; j <= limit; j += d) prime[j] = false;
        }
    }
    return prime;
}

void report_hit(Word p, Word q, Wide r, const char* powers, Counts& counts) {
    ++counts.hits;
    std::cout << powers << ' ' << p << ' ' << q << ' ' << decimal(r) << '\n';
}

Counts verify(Word begin, Word end) {
    // The ratio S*(p+1)/(D*p-S) decreases with p on this interval.
    const Word max_q = 2 + (Wide(2) * seed_sigma * (begin + 1)) /
                             (seed_deficit * begin - seed_sigma);
    const Wide max_s = Wide(seed_sigma) * end / 10;
    const Wide capacity = ~Wide(0);
    if (max_q >= (Word(1) << 31) || max_q < end ||
        max_s > capacity / (Wide(max_q) * max_q + max_q + 1)) {
        throw std::overflow_error("arithmetic bound failed");
    }
    const auto prime = sieve(max_q);
    std::vector<MiddlePrime> candidates;
    for (Word q = begin; q <= max_q; ++q) {
        if (!prime[q]) continue;
        const bool single = std::gcd(q + 1, seed / 5) == 1;
        const bool squared = std::gcd(q * q + q + 1, seed / 5) == 1;
        if (single || squared) {
            candidates.push_back({static_cast<std::uint32_t>(q), single, squared});
        }
    }
    auto lower_bound = [&](Word q) {
        return std::lower_bound(candidates.begin(), candidates.end(), q,
                                [](const MiddlePrime& c, Word x) { return c.value < x; });
    };
    Counts counts;
    for (Word p = begin; p < end; ++p) {
        if (!prime[p] || std::gcd(p + 1, seed / 5) != 1) continue;
        ++counts.first_primes;
        const Wide s = Wide(seed_sigma) * (p + 1) / 10;
        const Wide d = (Wide(seed_deficit) * p - seed_sigma) / 10;
        const Word low = std::max(p + 1, static_cast<Word>(s / d) + 1);
        const Word high = static_cast<Word>(2 * s / d) + 2;
        if (low > high) continue;
        counts.range_width += high - low + 1;
        const auto first = lower_bound(low);
        const auto stop = lower_bound(high + 1);
        counts.admissible_pairs += stop - first;
        for (auto it = first; it != stop; ++it) {
            const Word q = it->value;
            const Wide v = s * (q + 1);
            const Wide e = d * q - s;
            if (it->squared && e * q > s) {
                ++counts.middle_squared;
                const Wide denominator = e * q - s;
                const Wide numerator = v * q + s - 1;
                if (numerator % denominator == 0 && numerator / denominator > q) {
                    report_hit(p, q, numerator / denominator, "p q^2 r", counts);
                }
            }
            if (it->single) {
                // Deficiency of mpqr and abundance of mpqr^2 force this r.
                const Wide r = v / e + 1;
                if (r > q) {
                    ++counts.last_squared;
                    if ((e * r - v) * r == v - 1) {
                        report_hit(p, q, r, "p q r^2", counts);
                    }
                }
            }
        }
    }
    return counts;
}

int main(int argc, char** argv) {
    try {
        if (argc != 3) throw std::invalid_argument("supply begin and exclusive end");
        const Word begin = endpoint(argv[1]), end = endpoint(argv[2]);
        if (begin < first_supported || begin >= end || end > end_supported) {
            throw std::invalid_argument("expected 1010000 <= begin < end <= 1300000");
        }
        const Counts c = verify(begin, end);
        std::cout << '[' << begin << ',' << end << ") p=" << c.first_primes
                  << " range_width=" << c.range_width << " admissible_pairs=" << c.admissible_pairs
                  << " q^2r=" << c.middle_squared << " qr^2=" << c.last_squared
                  << " hits=" << c.hits << '\n';
        return c.hits == 0 ? 0 : 2;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
