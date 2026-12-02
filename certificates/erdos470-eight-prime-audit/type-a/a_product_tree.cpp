// Exact prime product and batched gcd for the outer A certificate.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

constexpr std::uint64_t core = 815634435;
constexpr std::uint64_t low = 2 * core - 8;
constexpr std::uint64_t high = 3 * core;

void multiply_primes(mpz_class& answer, const std::vector<std::uint32_t>& primes,
                     std::size_t first, std::size_t last) {
    if (last - first <= 32) {
        answer = 1;
        for (std::size_t index = first; index < last; index += 2) {
            std::uint64_t factor = primes[index];
            if (index + 1 < last) factor *= primes[index + 1];
            mpz_mul_ui(answer.get_mpz_t(), answer.get_mpz_t(), factor);
        }
        return;
    }
    const auto middle = first + (last - first) / 2;
    mpz_class right;
    multiply_primes(answer, primes, first, middle);
    multiply_primes(right, primes, middle, last);
    answer *= right;
}

void make_prime_product(const char* output) {
    std::vector<unsigned> base;
    constexpr unsigned limit = 50000;
    static_assert(std::uint64_t(limit) * limit > high);
    for (unsigned value = 3; value <= limit; value += 2) {
        bool prime = true;
        for (unsigned p : base) {
            if (p * p > value) break;
            if (value % p == 0) { prime = false; break; }
        }
        if (prime) base.push_back(value);
    }

    constexpr std::size_t block = 1 << 20;
    std::vector<std::uint32_t> primes;
    primes.reserve(42000000);
    for (std::uint64_t first = low + 1; first <= high; first += 2 * block) {
        const auto count = std::min<std::uint64_t>(block, (high - first) / 2 + 1);
        std::vector<char> sieve(count, 1);
        for (unsigned p : base) {
            auto multiple = (first + p - 1) / p * p;
            if (multiple % 2 == 0) multiple += p;
            for (auto pos = (multiple - first) / 2; pos < count; pos += p) sieve[pos] = 0;
        }
        for (std::size_t pos = 0; pos < count; ++pos) {
            if (sieve[pos]) primes.push_back(static_cast<std::uint32_t>(first + 2 * pos));
        }
    }
    std::cout << "prime interval count " << primes.size() << " endpoints "
              << primes.front() << ' ' << primes.back() << std::endl;
    assert(primes.size() == 38062587);
    mpz_class all;
    multiply_primes(all, primes, 0, primes.size());
    FILE* file = std::fopen(output, "wb");
    assert(file);
    const auto written = mpz_out_raw(file, all.get_mpz_t());
    const auto status = std::fclose(file);
    assert(written && status == 0);
    std::cout << "primorial bits " << mpz_sizeinbase(all.get_mpz_t(), 2) << std::endl;
}

std::size_t screen_block(const mpz_class& prime_product, const std::vector<unsigned char>& raw,
                         std::size_t count, std::ostream& output) {
    std::vector<std::vector<mpz_class>> tree(1);
    tree.front().resize(count);
    for (std::size_t j = 0; j < count; ++j) {
        mpz_import(tree.front()[j].get_mpz_t(), 16, -1, 1, 0, 0, &raw[16 * j]);
    }
    // Descendants divide their ancestor product. After the top reduction,
    // reducing each parent remainder modulo its children therefore suffices.
    while (tree.back().size() > 1) {
        const auto old = tree.size() - 1;
        tree.emplace_back((tree[old].size() + 1) / 2);
        auto& below = tree[old];
        auto& above = tree.back();
        for (std::size_t i = 0; i < above.size(); ++i) {
            const auto j = 2 * i;
            above[i] = below[j];
            if (j + 1 < below.size()) above[i] *= below[j + 1];
        }
    }
    std::vector<mpz_class> remainders{prime_product % tree.back().front()};
    while (tree.size() > 2) {
        tree.pop_back();
        auto& next = tree.back();
        for (std::size_t j = 0; j < next.size(); ++j) next[j] = remainders[j / 2] % next[j];
        remainders = std::move(next);
    }
    std::size_t possible = 0;
    for (std::size_t j = 0; j < count; ++j) {
        const auto& value = tree.front()[j];
        mpz_class divisor;
        mpz_gcd(divisor.get_mpz_t(), remainders[j / 2].get_mpz_t(), value.get_mpz_t());
        if (divisor > 1) {
            output << value << ' ' << divisor << '\n';
            ++possible;
        }
    }
    return possible;
}

void screen(const char* prime_file, const char* candidates, const char* output_file) {
    FILE* file = std::fopen(prime_file, "rb");
    assert(file);
    mpz_class prime_product;
    const auto read = mpz_inp_raw(prime_product.get_mpz_t(), file);
    std::fclose(file);
    assert(read > 0);

    std::ifstream input(candidates, std::ios::binary);
    std::ofstream output(output_file);
    assert(input && output);
    constexpr std::size_t capacity = 1 << 19;
    std::vector<unsigned char> buffer(capacity * 16);
    std::size_t examined = 0, possible = 0;
    while (input.read(reinterpret_cast<char*>(buffer.data()), buffer.size()) || input.gcount()) {
        const auto bytes = input.gcount();
        assert(bytes % 16 == 0);
        const auto count = static_cast<std::size_t>(bytes / 16);
        possible += screen_block(prime_product, buffer, count, output);
        examined += count;
        std::cout << "examined " << examined << " possible " << possible << std::endl;
    }
    assert(input.eof() && output.good());
    std::cout << "FINAL " << examined << ' ' << possible << std::endl;
}

int main(int argc, char** argv) {
#ifdef NDEBUG
    std::cerr << "Enable assertions for this verifier\n";
    return 2;
#endif
    static_assert(sizeof(unsigned long) >= 8, "This verifier requires 64-bit unsigned long");
    if (argc == 3 && std::string(argv[1]) == "primes") make_prime_product(argv[2]);
    else if (argc == 5 && std::string(argv[1]) == "gcd") screen(argv[2], argv[3], argv[4]);
    else return 2;
}
