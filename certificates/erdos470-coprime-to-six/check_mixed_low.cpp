// Exact check of p q r^2 and p q^2 r for specified small first primes p.
// Build with g++ -O3 -std=c++17 check_mixed_low.cpp -lgmpxx -lgmp -o check_mixed_low.
#include <algorithm>
#include <charconv>
#include <cstdint>
#include <cstring>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <vector>

using Word = std::uint64_t;
using Wide = unsigned __int128;
using Byte = unsigned char;
constexpr Word seed = 139013220150805ULL;
constexpr Word sigma = 278026164633600ULL;
constexpr Word deficit = 2 * seed - sigma;
constexpr Byte last_squared = 1;
constexpr Byte middle_squared = 2;

void set_wide(mpz_class& output, Wide value) {
    mpz_import(output.get_mpz_t(), 1, 1, sizeof(value), 0, 0, &value);
}

Word first_prime(std::string_view text) {
    Word p = 0;
    auto parsed = std::from_chars(text.data(), text.data() + text.size(), p);
    if (parsed.ec != std::errc() || parsed.ptr != text.data() + text.size() ||
        p < 1008563 || p >= 1010000 || std::gcd(p + 1, seed / 5) != 1) {
        throw std::invalid_argument("expected an admissible first prime in [1008563,1010000)");
    }
    for (Word i = 2; i * i <= p; ++i) {
        if (p % i == 0) throw std::invalid_argument("first factor is composite");
    }
    return p;
}

// Bits mark which patterns have a solution r != 0 modulo the small prime l.
Byte allowed_patterns(int q, int l, int s, int d) {
    if (q == 0) return 0;
    Byte allowed = 0;
    const int total = (s + d) % l;
    for (int r = 1; r < l; ++r) {
        if ((s * (q + 1) * (r * r + r + 1) - total * q * r * r - 1) % l == 0) {
            allowed |= last_squared;
        }
        if ((s * (q * q + q + 1) * (r + 1) - total * q * q * r - 1) % l == 0) {
            allowed |= middle_squared;
        }
    }
    return allowed;
}

struct Wheel {
    std::vector<Byte> pattern;
    std::size_t offset = 0;
};

Wheel build_wheel(const std::vector<int>& primes, Word first_odd, Wide s, Wide d) {
    std::size_t period = 1;
    for (int l : primes) period *= l;
    Wheel wheel{std::vector<Byte>(period, last_squared | middle_squared)};
    for (int l : primes) {
        for (int residue = 0; residue < l; ++residue) {
            const Byte allowed = allowed_patterns(residue, l, s % l, d % l);
            if (allowed == (last_squared | middle_squared)) continue;
            // At odd index i, q = first_odd + 2*i. (l+1)/2 is the inverse of 2.
            const int difference = (residue + l - static_cast<int>(first_odd % l)) % l;
            std::size_t i = difference * ((l + 1) / 2) % l;
            for (; i < period; i += l) wheel.pattern[i] &= allowed;
        }
    }
    return wheel;
}

void apply_wheel(Wheel& wheel, Byte* destination, std::size_t length, bool initialize) {
    std::size_t i = 0;
    while (i < length) {
        const std::size_t count = std::min(length - i, wheel.pattern.size() - wheel.offset);
        const Byte* source = wheel.pattern.data() + wheel.offset;
        if (initialize) {
            std::memcpy(destination + i, source, count);
        } else {
            for (std::size_t j = 0; j < count; ++j) destination[i + j] &= source[j];
        }
        i += count;
        wheel.offset = (wheel.offset + count) % wheel.pattern.size();
    }
}

struct Strike {
    Word prime;
    Word offset;
};

std::vector<Strike> larger_sieve_primes(Word first_odd, Word high) {
    Word root = 1;
    while ((root + 1) * (root + 1) <= high) ++root;
    std::vector<bool> prime(root + 1, true);
    for (Word i = 2; i * i <= root; ++i) {
        if (prime[i]) {
            for (Word j = i * i; j <= root; j += i) prime[j] = false;
        }
    }
    std::vector<Strike> strikes;
    for (Word i = 73; i <= root; i += 2) {
        if (!prime[i]) continue;
        Word delta = (i - first_odd % i) % i;
        if (delta % 2) delta += i;
        strikes.push_back({i, delta / 2});
    }
    return strikes;
}

bool verify(Word p) {
    const Wide s = Wide(sigma) * (p + 1) / 10;
    const Wide d = (Wide(deficit) * p - sigma) / 10;
    Word low = std::max(p + 1, static_cast<Word>(s / d) + 1);
    if (low % 2 == 0) ++low;
    const Word high = static_cast<Word>(2 * s / d) + 2;
    if (high >= (Word(1) << 38) || d >= s) throw std::overflow_error("range bound failed");
    std::vector<Wheel> wheels;
    for (const auto& group : std::vector<std::vector<int>>{
             {3, 5, 7, 11, 13, 17}, {19, 23, 29, 31}, {37, 41, 43},
             {47, 53, 59}, {61, 67, 71}}) {
        wheels.push_back(build_wheel(group, low, s, d));
    }
    auto strikes = larger_sieve_primes(low, high);
    constexpr std::size_t block_size = 262144;
    std::vector<Byte> flags(block_size);
    Word checks_last_squared = 0, checks_middle_squared = 0, hits = 0;
    mpz_class numerator, denominator, base, result;
    set_wide(base, s - 1);
    for (Word first = low; first <= high; first += 2 * block_size) {
        const Word length = std::min<Word>(block_size, (high - first) / 2 + 1);
        for (std::size_t i = 0; i < wheels.size(); ++i) {
            apply_wheel(wheels[i], flags.data(), length, i == 0);
        }
        for (Strike& strike : strikes) {
            Word i = strike.offset;
            for (; i < length; i += strike.prime) flags[i] = 0;
            strike.offset = i - length;
        }
        for (Word i = 0; i < length; ++i) {
            if (!flags[i]) continue;
            const Word q = first + 2 * i;
            const Wide e = d * q - s, v = s * (q + 1);
            if (flags[i] & last_squared) {
                const Wide r = v / e + 1;
                if (r > q) {
                    ++checks_last_squared;
                    if ((e * r - v) * r == v - 1) {
                        ++hits;
                        set_wide(result, r);
                        std::cout << "p q r^2 " << p << ' ' << q << ' ' << result << '\n';
                    }
                }
            }
            if ((flags[i] & middle_squared) && e * q > s) {
                ++checks_middle_squared;
                set_wide(denominator, e * q - s);
                set_wide(numerator, v);
                mpz_mul_ui(numerator.get_mpz_t(), numerator.get_mpz_t(), q);
                numerator += base;
                if (mpz_divisible_p(numerator.get_mpz_t(), denominator.get_mpz_t())) {
                    mpz_divexact(result.get_mpz_t(), numerator.get_mpz_t(), denominator.get_mpz_t());
                    if (mpz_cmp_ui(result.get_mpz_t(), q) > 0) {
                        ++hits;
                        std::cout << "p q^2 r " << p << ' ' << q << ' ' << result << '\n';
                    }
                }
            }
        }
    }
    std::cout << "p=" << p << " q=[" << low << ',' << high << "] qr^2=" << checks_last_squared
              << " q^2r=" << checks_middle_squared << " hits=" << hits << std::endl;
    return hits == 0;
}

int main(int argc, char** argv) {
    static_assert(sizeof(unsigned long) >= sizeof(Word), "64-bit GMP word required");
    try {
        if (argc < 2) throw std::invalid_argument("supply one or more first primes");
        bool passed = true;
        for (int i = 1; i < argc; ++i) {
            if (!verify(first_prime(argv[i]))) passed = false;
        }
        return passed ? 0 : 2;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
