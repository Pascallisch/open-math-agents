// Native inner loop for check_distinct_next.py. Requires unsigned 128-bit integers.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
using Signed = std::int64_t;
using Wide = unsigned __int128;

constexpr Word base = 139013220150805ULL;
constexpr Word base_sigma = 278026164633600ULL;
constexpr Word sieve_limit = 4100000;
constexpr Wide capacity = ~Wide(0);

Wide parse_wide(const std::string& text) {
    Wide value = 0;
    for (char c : text) {
        if (c < '0' || c > '9') throw std::invalid_argument("invalid decimal digit");
        const Word digit = c - '0';
        if (value > (capacity - digit) / 10) throw std::overflow_error("integer too large");
        value = 10 * value + digit;
    }
    return value;
}

std::string decimal(Wide value) {
    if (value < 10) return std::string(1, static_cast<char>('0' + value));
    return decimal(value / 10) + static_cast<char>('0' + value % 10);
}

Word inverse(Word a, Word q) {
    Signed r = q, s = a, x = 0, y = 1;
    while (s != 0) {
        const Signed quotient = r / s;
        const Signed remainder = r - quotient * s;
        const Signed next = x - quotient * y;
        r = s;
        s = remainder;
        x = y;
        y = next;
    }
    if (r != 1) throw std::logic_error("modulus and middle prime have a common factor");
    return x < 0 ? static_cast<Word>(x + static_cast<Signed>(q)) : static_cast<Word>(x);
}

std::vector<Word> eligible_primes() {
    std::vector<bool> prime(sieve_limit + 1, true);
    prime[0] = prime[1] = false;
    for (Word d = 2; d * d <= sieve_limit; ++d) {
        if (prime[d]) {
            for (Word j = d * d; j <= sieve_limit; j += d) prime[j] = false;
        }
    }
    std::vector<Word> result;
    for (Word q = 2; q <= sieve_limit; ++q) {
        if (prime[q] && std::gcd(q + 1, base / 5) == 1) result.push_back(q);
    }
    return result;
}

struct Counts {
    Word pairs = 0, near_odd = 0, products = 0;
};

void check_first(Word p, Word low_q, Word stop_q, Wide residue, Wide quotient,
                 const std::vector<Word>& primes, Counts& counts) {
    if (p < 2300000 || p >= 2800000 || low_q <= p || stop_q > sieve_limit || low_q > stop_q)
        throw std::invalid_argument("unsupported interval");
    const Wide a = Wide(base) * p / 5;
    const Wide sigma = Wide(base_sigma) * (p + 1);
    const Wide modulus = 8 * (sigma / 10);
    if (residue >= modulus || quotient > 8 * a + 1) throw std::invalid_argument("invalid residue");

    const auto begin = std::lower_bound(primes.begin(), primes.end(), low_q);
    const auto end = std::lower_bound(primes.begin(), primes.end(), stop_q);
    for (auto it = begin; it != end; ++it) {
        const Word q = *it;
        ++counts.pairs;
        const Wide w = sigma * (q + 1);
        if (10 * a * q <= w) throw std::logic_error("prefix must be deficient");
        const Wide d = 10 * a * q - w;
        const Wide near = w / d + 1;
        if (near > q && near % 2 != 0) {
            ++counts.near_odd;
            const Wide den = d * near - w, num = w * (near + 1) - 10;
            if (num % den == 0 && num / den > near && (num / den) % 2 != 0)
                std::cout << "NEAR " << p << ' ' << q << ' ' << decimal(near)
                          << ' ' << decimal(num / den) << '\n';
        }
        const Wide h = std::max(Wide(q) + 1, near + 1);
        const Wide den = d * h - w, num = w * (h + 1) - 10;
        const Wide low = h * h;
        // Split the product before multiplication to avoid forming h*num.
        const Wide high = h * (num / den) + h * (num % den) / den;
        if (low > high) continue;

        // Find U with q*U = residue (mod modulus), using an inverse modulo q.
        const Word k = (q - static_cast<Word>(residue % q)) * inverse(modulus % q, q) % q;
        Wide first = (residue + modulus * k) / q;
        if (first < low) first += (low - first + modulus - 1) / modulus * modulus;
        for (Wide u = first; u <= high; u += modulus) {
            ++counts.products;
            const Wide t = (q * u - residue) / modulus;
            const Wide dividend = quotient + 8 * a * t;
            // Python performs the discriminant check on every survivor.
            if (dividend % (q + 1) == 0)
                std::cout << "CHECK " << p << ' ' << q << ' ' << decimal(h) << ' '
                          << decimal(u) << ' ' << decimal(dividend / (q + 1)) << '\n';
        }
    }
}

int main() {
    const auto primes = eligible_primes();
    Counts counts;
    Word p, low_q, stop_q;
    std::string residue, quotient;
    while (std::cin >> p >> low_q >> stop_q >> residue >> quotient)
        check_first(p, low_q, stop_q, parse_wide(residue), parse_wide(quotient), primes, counts);
    std::cout << "COUNTS " << counts.pairs << ' ' << counts.near_odd << ' ' << counts.products << '\n';
}
