// Prefix-first independent enumeration of primitive abundant odd numbers with
// six distinct primes.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <vector>
using Z = mpz_class;
using U = unsigned long;
struct Field {
  U p;
  unsigned e;
};
struct Pair {
  Z power, sum;
};
Pair block(U p, unsigned a) {
  Z v = 1, s = 1;
  for (unsigned i = 0; i < a; i++) {
    v *= p;
    s += v;
  }
  return {v, s};
}
Z raised(const Z &x, unsigned n) {
  Z z;
  mpz_pow_ui(z.get_mpz_t(), x.get_mpz_t(), n);
  return z;
}
struct Replay {
  static constexpr U bound = 3000000;
  std::vector<bool> composite = std::vector<bool>(bound + 1, false);
  std::vector<U> primes;
  std::vector<Field> prefix;
  std::vector<U> by_weight;
  std::ofstream output;
  U largest_5 = 0, largest_6 = 0;
  unsigned limit;
  Replay(unsigned k, const char *path)
      : by_weight(k + 1), output(path), limit(k) {
    if (!output)
      throw std::runtime_error("Cannot open ledger.");
    composite[0] = composite[1] = true;
    for (U i = 2; i <= bound; ++i)
      if (!composite[i]) {
        primes.push_back(i);
        if (i <= bound / i)
          for (U j = i * i; j <= bound; j += i)
            composite[j] = true;
      }
  }
  bool prime(U p) const {
    if (p <= bound)
      return !composite[p];
    for (U q : primes) {
      if (q > p / q)
        return true;
      if (p % q == 0)
        return false;
    }
    for (U q = primes.back() + 2; q <= p / q; q += 2)
      if (p % q == 0)
        return false;
    return true;
  }
  static bool possible(const Z &m, const Z &s, U p, unsigned left,
                       unsigned budget) {
    // Giving all unknown primes the smallest possible value is an upper bound.
    // Each next increment in a given exponent has successively less relative
    // effect.
    unsigned base = budget / left, bigger = budget % left;
    auto low = block(p, base), high = block(p, base + 1);
    return s * raised(low.sum, left - bigger) * raised(high.sum, bigger) >
           2 * m * raised(low.power, left - bigger) *
               raised(high.power, bigger);
  }
  void last(const Z &m, const Z &s, const Z &max_prefix_sum, unsigned a,
            unsigned spent) {
    U lower = prefix.back().p + 2;
    Z upper = (2 * m - 1) / (2 * m - s);
    if (upper < lower)
      return;
    if (!upper.fits_ulong_p())
      throw std::overflow_error("Last-prime cap exceeds integer type.");
    U high = upper.get_ui();
    auto abundant = [&](U q) {
      auto b = block(q, a);
      return s * b.sum > 2 * m * b.power;
    };
    auto reduced = [&](U q) {
      auto b = block(q, a);
      Z all = s * b.sum, excess = all - 2 * m * b.power;
      // sigma(n/p)/(n/p) = (sigma(n)/n)(1-1/sigma(p^e)).
      return excess * std::max(max_prefix_sum, b.sum) < all;
    };
    if (!abundant(lower) || !reduced(high))
      return;
    U lo = lower, hi = high;
    while (lo < hi) {
      U mid = lo + (hi - lo) / 2;
      if (reduced(mid))
        hi = mid;
      else
        lo = mid + 1;
    }
    U start = lo;
    if (!abundant(start))
      return;
    hi = high;
    while (lo < hi) {
      U mid = lo + (hi - lo + 1) / 2;
      if (abundant(mid))
        lo = mid;
      else
        hi = mid - 1;
    }
    U stop = lo;
    start |= 1;
    if (!(stop & 1))
      --stop;
    while (start <= stop && !prime(start))
      start += 2;
    while (start <= stop && !prime(stop))
      stop -= 2;
    if (start > stop)
      return;
    for (auto b : prefix)
      output << b.p << '\t';
    for (auto b : prefix)
      output << b.e << '\t';
    output << a << '\t' << start << '\t' << stop << '\n';
    ++by_weight[spent + a];
    largest_5 = std::max(largest_5, prefix.back().p);
    largest_6 = std::max(largest_6, stop);
  }
  void walk(const Z &m, const Z &s, const Z &max_sum, unsigned budget) {
    unsigned left = 6 - prefix.size();
    if (left == 1) {
      for (unsigned a = 1; a <= budget; a++)
        last(m, s, max_sum, a, limit - budget);
      return;
    }
    U p = prefix.empty() ? 3 : prefix.back().p + 2;
    for (; possible(m, s, p, left, budget); p += 2)
      if (prime(p)) {
        Z v = m, t = 1, w = 1;
        for (unsigned a = 1; a <= budget - left + 1; ++a) {
          v *= p;
          w *= p;
          t += w;
          if (s * t >= 2 * v)
            break;
          prefix.push_back({p, a});
          walk(v, s * t, std::max(max_sum, t), budget - a);
          prefix.pop_back();
        }
      }
  }
  void run() {
    walk(1, 1, 1, limit);
    U count = 0;
    for (unsigned i = 6; i <= limit; ++i) {
      count += by_weight[i];
      std::cout << "Multiplicity " << i << ": " << by_weight[i]
                << " prime intervals\n";
    }
    std::cout << "Total prime intervals " << count
              << "\nLargest fifth and sixth primes " << largest_5 << " "
              << largest_6 << '\n';
  }
};
int main(int argc, char **argv) {
  if (argc != 3) {
    std::cerr << "Usage: replay_six MAX_WEIGHT LEDGER_FILE\n";
    return 2;
  }
  unsigned weight = std::stoul(argv[1]);
  if (weight < 6)
    throw std::invalid_argument("Minimum weight is 6.");
  Replay(weight, argv[2]).run();
}
