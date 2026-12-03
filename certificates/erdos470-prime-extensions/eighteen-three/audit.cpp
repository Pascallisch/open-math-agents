// Check a fixed seed exponent by choosing the other exponent before the final
// two primes.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <vector>

using Z = mpz_class;
using U = unsigned long;
static_assert(sizeof(U) >= 8);

std::vector<U> primes(U cap) {
  std::vector<bool> keep(cap + 1, true);
  std::vector<U> list;
  for (U p = 2; p <= cap; ++p) {
    if (!keep[p])
      continue;
    list.push_back(p);
    if (p <= cap / p)
      for (U a = p * p; a <= cap; a += p)
        keep[a] = false;
  }
  return list;
}
Z power(U p, U e) {
  Z z;
  mpz_ui_pow_ui(z.get_mpz_t(), p, e);
  return z;
}
Z block(U p, const Z &z) { return (p * z - 1) / (p - 1); }
Z gcd_z(const Z &a, const Z &b) {
  Z g;
  mpz_gcd(g.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
  return g;
}
Z root(const Z &value) {
  Z v;
  mpz_sqrt(v.get_mpz_t(), value.get_mpz_t());
  return v;
}
U word(const Z &x) {
  assert(x >= 0 && x.fits_ulong_p());
  return x.get_ui();
}

struct Ratio {
  Z n, d;
};
Ratio limit(const Z &h, const Z &v, U t, U minimum) {
  Z n = t * v, d = (t - 1) * h;
  if (n < 2 * d)
    return {n, d};
  assert(n != 2 * d);
  Z z = power(t, minimum);
  if (block(t, z) * v >= 2 * h * z)
    return {0, 1};
  while (block(t, t * z) * v < 2 * h * t * z)
    z *= t;
  return {block(t, z) * v, h * z};
}

struct Row {
  U r, cap;
  Z h, v;
};
struct Counts {
  U exps = 0, trials = 0, integral = 0;
};

void pair_check(const Z &n, const Z &s, U r, U cap, const std::vector<U> &list,
                Counts &counts, bool control) {
  Z g = gcd_z(2 * n, s);
  if (18 % g != 0)
    return;
  Z d = (2 * n - s) / g, b = s / g, F = (2 * n / g) * b - d * (18 / g);
  if (F <= 1)
    return;
  ++counts.exps;
  Z lo = b / d, hi = (b + root(F - 1)) / d;
  if (lo >= cap || hi <= r)
    return;
  U upper = hi >= cap ? cap : word(hi);
  U lower = std::max(r, word(lo));
  auto it = std::upper_bound(list.begin(), list.end(), lower);
  for (; it != list.end() && *it <= upper; ++it) {
    U p = *it;
    if (!control && p % 3 != 1)
      continue;
    ++counts.trials;
    Z x = d * p - b;
    if (F % x != 0)
      continue;
    Z y = F / x;
    if ((y + b) % d != 0)
      continue;
    Z q = (y + b) / d;
    assert(q > p && s * (p + 1) * (q + 1) == 2 * n * p * q + 18);
    ++counts.integral;
    if (control) {
      assert(p == 7 && q == 101);
      continue;
    }
    std::ofstream("ALERT-native.txt") << "prior " << n << " p " << p << " q "
                                      << q << " N " << n * p * q << "\n";
    throw std::runtime_error("Verify the integral candidate.");
  }
}

void run(U t, U e, bool remaining) {
  assert((t == 3 && e >= 4) || (t == 7 && e >= 2));
  U u = 10 - t, low = remaining ? (u == 3 ? 66 : 6) : (u == 3 ? 4 : 2);
  Z z = power(t, e), core = Z(169) * 361 * z, div = Z(183) * 381 * block(t, z);
  auto base = limit(core, div, u, low);
  std::vector<Row> rows;
  U largest = 19;
  if (18 % gcd_z(2 * core * u, div) == 0) {
    // (1+1/r)^3 <= 1+7/r. The separate r test below is exact.
    U maxr = word(7 * base.n / (2 * base.d - base.n));
    for (U r : primes(maxr)) {
      Z rp = Z(r) + 1;
      if (r <= 19 || r % 3 != 1 ||
          base.n * rp * rp * rp <= 2 * base.d * r * r * r)
        continue;
      Z h = core * r, v = div * rp;
      if (18 % gcd_z(2 * h * u, v) != 0)
        continue;
      auto bounds = limit(h, v, u, low);
      U cap = word(3 * bounds.n / (2 * bounds.d - bounds.n));
      if (cap > r) {
        rows.push_back({r, cap, h, v});
        largest = std::max(largest, cap);
      }
    }
  }
  auto list = primes(largest);
  Counts c;
  for (const auto &rr : rows) {
    Z hmax = rr.h * rr.cap, vmax = rr.v * (rr.cap + 1);
    // This bounds every possible power before p is chosen, including both signs
    // of D.
    Z top = (u - 1) * (2 * hmax * vmax + 18 * (u * vmax + 2 * (u - 1) * hmax)) +
            vmax;
    U exponent = low;
    for (Z Zfree = power(u, low); Zfree <= top; Zfree *= u, ++exponent) {
      if (remaining && (u == 7 ? exponent % 3 != 0 : exponent % 3 == 2))
        continue;
      Z n = rr.h * Zfree, s = rr.v * block(u, Zfree);
      if (s >= 2 * n)
        break;
      pair_check(n, s, rr.r, rr.cap, list, c, false);
    }
  }
  std::cout << "fixed " << t << " exponent " << e << " rows " << rows.size()
            << " prime cap " << largest << " exponent contexts " << c.exps
            << " exact prime trials " << c.trials << " integral " << c.integral
            << "\n"
            << std::flush;
}

int main(int argc, char **argv) {
#ifdef NDEBUG
  return 2;
#endif
  bool remaining = argc > 1 && std::string(argv[1]) == "--remaining";
  int first = remaining ? 2 : 1;
  if (argc - first < 2 || (argc - first) % 2)
    return 2;
  Counts controls;
  pair_check(45, 78, 5, 7, primes(7), controls, true);
  assert(controls.integral == 1);
  for (int i = first; i < argc; i += 2)
    run(std::stoul(argv[i]), std::stoul(argv[i + 1]), remaining);
}
