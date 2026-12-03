#include <algorithm>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using Integer = mpz_class;

static bool prime(int n) {
  if (n < 2)
    return false;
  for (int d = 2; d * d <= n; ++d)
    if (n % d == 0)
      return false;
  return true;
}

struct Census {
  std::vector<int> primes, prefix, pi;
  std::uint64_t full = 0;
  std::vector<std::vector<Integer>> top, bottom;
  std::size_t end = 0;
  std::uint64_t roots = 0, passing = 0, crossing = 0;
  Integer largest = 0;
  std::vector<int> extremal;
  static void add(std::uint64_t &value, std::uint64_t delta) {
    if (delta > std::numeric_limits<std::uint64_t>::max() - value)
      throw std::overflow_error("count");
    value += delta;
  }
  Census() {
    const int limit = 12461463;
    std::vector<bool> sieve(limit + 1, true);
    sieve[0] = sieve[1] = false;
    for (int p = 2; p <= limit / p; ++p)
      if (sieve[p])
        for (int i = p * p; i <= limit; i += p)
          sieve[i] = false;
    pi.assign(limit + 1, 0);
    for (int i = 2; i <= limit; ++i)
      pi[i] = pi[i - 1] + sieve[i];
    for (int p = 109; p < 2000; ++p)
      if ((p == 109 || p > 135) && prime(p))
        primes.push_back(p);
    end = std::upper_bound(primes.begin(), primes.end(), 1141) - primes.begin();
    top.assign(end, std::vector<Integer>(27, 1));
    bottom = top;
    for (std::size_t i = 0; i < end; ++i)
      for (int k = 1; k <= 26; ++k) {
        top[i][k] = top[i][k - 1] * primes.at(i + k - 1);
        bottom[i][k] = bottom[i][k - 1] * (primes.at(i + k - 1) - 1);
      }
  }
  bool can(std::size_t i, int left, const Integer &n, const Integer &d) const {
    return n * top[i][left] > d * bottom[i][left];
  }
  void last(std::size_t start, const Integer &n, const Integer &d) {
    if (start >= end || !can(start, 2, n, d))
      return;
    if (n >= d)
      throw std::runtime_error("24 saturated indices must be deficient");
    add(roots, 1);
    std::size_t lo = start, hi = end;
    while (lo + 1 < hi) {
      std::size_t mid = lo + (hi - lo) / 2;
      if (can(mid, 2, n, d))
        lo = mid;
      else
        hi = mid;
    }
    const std::size_t last = lo + 1;
    const Integer gap = d - n;
    lo = start;
    hi = last;
    // The p-prefix crosses two in the limiting indices iff p*(d-n)<d.
    while (lo < hi) {
      std::size_t mid = lo + (hi - lo) / 2;
      if (gap * primes[mid] < d)
        lo = mid + 1;
      else
        hi = mid;
    }
    add(crossing, lo - start);
    add(passing, last - lo);
    if (lo == last)
      return;
    for (std::size_t i = lo; i < last; ++i) {
      int v = primes[i];
      Integer a = gap * v - d;
      if (a <= 0)
        throw std::runtime_error("nonpositive gap");
      Integer cap = (d * (v - 1) - 1) / a;
      if (cap >= pi.size() || cap <= v)
        throw std::runtime_error("prime count range");
      add(full, pi[cap.get_ui()] - pi[v]);
    }
    int p = primes[lo];
    Integer denominator = gap * p - d;
    if (denominator <= 0)
      throw std::runtime_error("zero limiting gap");
    Integer cap = (d * (p - 1) - 1) / denominator;
    if (cap > largest) {
      largest = cap;
      extremal = prefix;
      extremal.push_back(p);
    }
  }
  void walk(std::size_t start, int left, const Integer &n, const Integer &d) {
    if (left == 2) {
      last(start, n, d);
      return;
    }
    for (std::size_t i = start; i + left - 2 < end; ++i) {
      if (!can(i, left, n, d))
        break;
      int p = primes[i];
      prefix.push_back(p);
      walk(i + 1, left - 1, n * p, d * (p - 1));
      prefix.pop_back();
    }
  }
};

int main(int argc, char **argv) {
  Census c;
  if (argc > 2)
    return 2;
  int restrict_first = argc == 2 ? std::stoi(argv[1]) : 0;
  for (std::size_t i = 0; i < c.end && c.can(i, 26, 7, 8); ++i) {
    int p = c.primes[i];
    if (restrict_first && p != restrict_first)
      continue;
    c.prefix = {p};
    c.walk(i + 1, 25, Integer(7 * p), Integer(8 * (p - 1)));
    std::cout << "through " << p << " viable_24 " << c.roots << " deficient_25 "
              << c.passing << " full_supports " << c.full << " crossing_25 "
              << c.crossing << " last_prime_cap " << c.largest << "\n"
              << std::flush;
  }
  std::cout << "extremal";
  for (int p : c.extremal)
    std::cout << " " << p;
  std::cout << "\n";
}
