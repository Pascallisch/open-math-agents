// Enumerate all admissible changes to the smallest 583-prime prefix, then
// recover the last prime modulo 2^64.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using Z = mpz_class;
constexpr U A = 147665553408UL, B = 147793734935UL, C = 110881, K = 584,
            HI = 1201303, SCALE = 1000000000000UL;
struct Item {
  unsigned cost;
  U factor;
};
U inv(U n) {
  if (!(n & 1))
    throw std::logic_error("inverse of an even integer");
  U x = 1;
  for (int i = 0; i < 6; ++i)
    x *= 2 - n * x;
  if (n * x != 1)
    throw std::logic_error("inverse");
  return x;
}
std::vector<int> getprimes() {
  std::vector<bool> composite(HI + 1);
  for (int p = 2; p <= int(HI) / p; ++p)
    if (!composite[p])
      for (int j = p * p; j <= int(HI); j += p)
        composite[j] = true;
  std::vector<int> result;
  for (int p = 665311; p <= int(HI); p += 2)
    if (!composite[p] && std::gcd(U(p + 1), B) == 1)
      result.push_back(p);
  return result;
}
struct Side {
  std::vector<Item> pool;
  std::vector<unsigned> cumulative{0};
  void add(unsigned cost, U factor) {
    pool.push_back({cost, factor});
    cumulative.push_back(cumulative.back() + cost);
  }
  void choices(unsigned i, unsigned k, unsigned max, unsigned cost, U factor,
               std::vector<Item> &out) const {
    if (!k) {
      out.push_back({cost, factor});
      return;
    }
    for (; i + k <= pool.size(); ++i) {
      if (cost + cumulative[i + k] - cumulative[i] > max)
        break;
      choices(i + 1, k - 1, max, cost + pool[i].cost, factor * pool[i].factor,
              out);
    }
  }
};
int main(int argc, char **argv) {
  const bool conditional = argc >= 5 && std::string(argv[2]) == "--slice";
  const bool prefix = argc >= 5 && std::string(argv[2]) == "--prefix";
  const bool ranged = conditional || prefix;
  const bool control = (argc == 3 || (ranged && argc == 6)) &&
                       std::string(argv[argc - 1]) == "--control";
  if (ranged ? (argc != 5 && !(argc == 6 && control))
             : (argc != 2 && !(argc == 3 && control)))
    return 2;
  const U L = std::stoul(argv[1]);
  const U first = ranged ? std::stoul(argv[3]) : 665311;
  const U upper = ranged ? std::stoul(argv[4]) : HI;
  if (L > upper || upper > HI || L < 665311)
    return 2;
  if ((prefix && first <= upper) || (conditional && L <= first) ||
      (!ranged && L < 1190000))
    return 2;
  auto ps = getprimes();
  if (ps.size() != 21945)
    throw std::logic_error("eligible prime count");
  const auto isolated_begin = std::lower_bound(ps.begin(), ps.end(), L);
  const auto isolated_end = std::upper_bound(ps.begin(), ps.end(), upper);
  if (isolated_begin == isolated_end)
    throw std::logic_error("empty distinguished-prime interval");
  const std::vector<U> distinguished(isolated_begin, isolated_end);
  if (ranged) {
    ps.erase(ps.begin(), std::lower_bound(ps.begin(), ps.end(), first));
    if (conditional)
      ps.erase(std::upper_bound(ps.begin(), ps.end(), upper), ps.end());
    if (ps.size() < K || U(ps.front()) != first)
      throw std::logic_error("invalid first reference prime");
  }
  if (conditional) {
    Z n0 = A, d0 = B;
    for (unsigned j = 0; j < K - 1; ++j) {
      n0 *= ps[j] + 1;
      d0 *= ps[j];
    }
    if (n0 >= d0 || n0 * (upper + 1) <= d0 * upper ||
        n0 * (upper + 2) > d0 * (upper + 1))
      throw std::logic_error("conditional upper endpoint");
  }
  const U pivot = ps[K - 2];
  U t0 = 1;
  Z n = A * (L + 1), d = B * L;
  for (unsigned i = 0; i < K - 1; ++i) {
    t0 *= U(ps[i]);
    n *= ps[i] + 1;
    d *= ps[i];
  }
  Z D = (SCALE * (n - d) - 1) / d;
  if (n <= d || !D.fits_uint_p())
    throw std::logic_error("budget");
  const unsigned budget = D.get_ui();
  Side holes, extra;
  auto weight = [pivot](U p) {
    return SCALE * (std::max(p, pivot) - std::min(p, pivot)) /
           (std::min(p, pivot) * (std::max(p, pivot) + 1));
  };
  for (int j = K - 2; j >= 0; --j) {
    U p = ps[j], w = weight(p);
    if (w > budget)
      break;
    holes.add(w, p);
  }
  for (unsigned j = K - 1; j < ps.size(); ++j) {
    U p = ps[j], w = weight(p);
    if (w > budget)
      break;
    extra.add(w, inv(p));
  }
  if (extra.pool.empty() || holes.pool.empty())
    throw std::logic_error("empty pools");
  U residue = U(0) - C;
  residue *= inv(B) * inv(t0);
  U expected = 0;
  if (control) {
    if (!ranged && L != 1200000)
      return 2;
    expected = distinguished.front();
    residue = expected * U(ps[K - 1]) * inv(pivot);
  }

  U total = 0, na = 0, nb = 0;
  for (unsigned h = 0;
       h < holes.cumulative.size() && h < extra.cumulative.size(); ++h) {
    if (holes.cumulative[h] + extra.cumulative[h] > budget)
      break;
    std::vector<Item> dels, adds;
    holes.choices(0, h, budget - extra.cumulative[h], 0, residue, dels);
    extra.choices(0, h, budget - holes.cumulative[h], 0, 1, adds);
    std::sort(adds.begin(), adds.end(),
              [](const Item &a, const Item &b) { return a.cost < b.cost; });
    na += dels.size();
    nb += adds.size();
    for (auto e : dels) {
      auto end = std::upper_bound(
          adds.begin(), adds.end(), budget - e.cost,
          [](unsigned w, const Item &other) { return w < other.cost; });
      total += end - adds.begin();
      for (auto it = adds.begin(); it != end; ++it) {
        U q = e.factor * it->factor;
        if (q >= L && q <= upper) {
          if (control) {
            if (q == expected && h == 1) {
              std::cout << "synthetic one-swap control recovered " << q << "\n";
              return 0;
            }
            continue;
          }
          std::ofstream("ALERT-tail.txt")
              << "threshold " << L << " possible last integer " << q << " h "
              << h << "\n";
          throw std::runtime_error("Inspect the possible modular candidate.");
        }
      }
    }
  }
  if (control)
    throw std::logic_error("Lost the one-swap positive control");
  if (prefix)
    std::cout << "remaining primes from " << first << " distinguished through "
              << upper << " ";
  if (conditional)
    std::cout << "first " << first << " ceiling " << upper << " ";
  std::cout << "threshold " << L << " budget " << budget << " removals " << na
            << " additions " << nb << " candidate prefixes " << total
            << " modular hits 0\n";
}
