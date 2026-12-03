// Recover the admissible end interval independently with prime-distance bounds
// and a two-modulus join.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
using W = std::uint32_t;
using Z = mpz_class;
constexpr U A = 147665553408UL, B = 147793734935UL, C = 110881,
            M = 3486784401UL;
constexpr W K = 584, UP = 1201303;
struct Residues {
  W three, two;
  static Residues from(U x) { return {W(x % M), W(x)}; }
  Residues times(Residues b) const {
    return {W(U(three) * b.three % M), W(U(two) * b.two)};
  }
  U key() const { return (U(three) << 32) | two; }
};
U inverse(U a, U mod) {
  Z res, base = a, m = mod;
  if (!mpz_invert(res.get_mpz_t(), base.get_mpz_t(), m.get_mpz_t()))
    throw std::logic_error("no inverse");
  return res.get_ui();
}
Residues inverse(Residues x) {
  return {W(inverse(x.three, M)), W(inverse(x.two, U(1) << 32))};
}
struct Entry {
  W distance;
  Residues prod;
};

std::vector<W> prime_list() {
  std::vector<W> divisors, eligible;
  for (W r = 2; r <= 1100; ++r) {
    bool ok = true;
    for (W p : divisors) {
      if (p * p > r)
        break;
      if (r % p == 0) {
        ok = false;
        break;
      }
    }
    if (ok)
      divisors.push_back(r);
  }
  for (W n = 665311; n <= UP; n += 2) {
    if (std::gcd(U(n) + 1, B) != 1)
      continue;
    bool ok = true;
    for (W r : divisors) {
      if (r * r > n)
        break;
      if (n % r == 0) {
        ok = false;
        break;
      }
    }
    if (ok)
      eligible.push_back(n);
  }
  return eligible;
}

using Groups = std::vector<std::vector<Entry>>;
Groups subsets(const std::vector<Entry> &pool, const std::vector<Entry> &other,
               W budget) {
  std::vector<W> least{0};
  for (auto x : other) {
    if (least.back() + x.distance > budget)
      break;
    least.push_back(least.back() + x.distance);
  }
  Groups lists(least.size());
  auto extend = [&](auto &&self, W i, W h, W cost, Residues running) -> void {
    lists[h].push_back({cost, running});
    if (h + 1 >= least.size())
      return;
    for (; i < pool.size(); ++i) {
      W next = cost + pool[i].distance;
      if (next + least[h + 1] > budget)
        break;
      self(self, i + 1, h + 1, next, running.times(pool[i].prod));
    }
  };
  extend(extend, 0, 0, 0, {1, 1});
  return lists;
}

int main(int argc, char **argv) {
  const bool conditional = argc >= 5 && std::string(argv[2]) == "--slice";
  const bool prefix = argc >= 5 && std::string(argv[2]) == "--prefix";
  const bool ranged = conditional || prefix;
  const bool control = (argc == 3 || (ranged && argc == 6)) &&
                       std::string(argv[argc - 1]) == "--control";
  if (ranged ? (argc != 5 && !(argc == 6 && control))
             : (argc != 2 && !(argc == 3 && control)))
    return 2;
  const W low = std::stoul(argv[1]);
  const W first = ranged ? std::stoul(argv[3]) : 665311;
  const W upper = ranged ? std::stoul(argv[4]) : UP;
  if (low > upper || upper > UP || low < 665311)
    return 2;
  if ((prefix && first <= upper) || (conditional && low <= first) ||
      (!ranged && low < 1190000))
    return 2;
  auto ps = prime_list();
  if (ps.size() != 21945)
    throw std::logic_error("eligible prime count");
  const auto isolated_begin = std::lower_bound(ps.begin(), ps.end(), low);
  const auto isolated_end = std::upper_bound(ps.begin(), ps.end(), upper);
  if (isolated_begin == isolated_end)
    throw std::logic_error("empty distinguished-prime interval");
  const std::vector<W> distinguished(isolated_begin, isolated_end);
  if (ranged) {
    ps.erase(ps.begin(), std::lower_bound(ps.begin(), ps.end(), first));
    if (conditional)
      ps.erase(std::upper_bound(ps.begin(), ps.end(), upper), ps.end());
    if (ps.size() < K || W(ps.front()) != first)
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
  Z den = B * low, n = A * (low + 1);
  Residues base{1, 1};
  for (W i = 0; i < K - 1; ++i) {
    n *= ps[i] + 1;
    den *= ps[i];
    base = base.times(Residues::from(ps[i]));
  }
  Z slack = n - den;
  W pivot = ps[K - 2];
  if (slack <= 0 || den <= slack * pivot)
    throw std::logic_error("defect");
  Z cap = (pivot * (den + slack) - 1) / (den - slack * pivot);
  Z budget_z = (slack * pivot * (cap + 1) - 1) / den;
  if (!cap.fits_uint_p() || !budget_z.fits_uint_p())
    throw std::logic_error("range");
  W bound = cap.get_ui(), budget = budget_z.get_ui();
  std::vector<Entry> small, big;
  for (W i = 0; i < K - 1; ++i) {
    W p = ps[K - 2 - i];
    if (pivot - p > budget)
      break;
    small.push_back({pivot - p, Residues::from(p)});
  }
  for (W i = K - 1; i < ps.size(); ++i) {
    W p = ps[i];
    if (p > bound || p - pivot > budget)
      break;
    big.push_back({p - pivot, Residues::from(p)});
  }
  auto removed = subsets(small, big, budget),
       added = subsets(big, small, budget);
  // The product of all successors is divisible by 2^32 and 3^20.
  Residues target{W((M - C) % M), W(0) - W(C)};
  target = target.times(inverse(Residues::from(B))).times(inverse(base));
  W expected = 0;
  if (control) {
    if (!ranged && low != 1200000)
      return 2;
    expected = distinguished.front();
    target = Residues::from(expected)
                 .times(Residues::from(ps[K - 1]))
                 .times(inverse(Residues::from(pivot)));
  }

  std::vector<std::pair<W, Residues>> terminals;
  for (W p : distinguished)
    terminals.push_back({p, target.times(inverse(Residues::from(p)))});
  U probes = 0;
  for (W h = 0; h < std::min(removed.size(), added.size()); ++h) {
    std::unordered_map<U, W> least;
    least.reserve(added[h].size());
    for (auto x : added[h]) {
      auto inserted = least.emplace(x.prod.key(), x.distance);
      if (!inserted.second)
        inserted.first->second = std::min(inserted.first->second, x.distance);
    }
    for (auto [q, scale] : terminals) {
      for (auto x : removed[h]) {
        ++probes;
        auto it = least.find(x.prod.times(scale).key());
        if (it != least.end() && it->second + x.distance <= budget) {
          if (control) {
            if (q == expected && h == 1) {
              std::cout << "synthetic one-swap control recovered " << q << "\n";
              return 0;
            }
            continue;
          }
          std::ofstream("ALERT-tail-audit.txt")
              << "threshold " << low << " q " << q << " h " << h << "\n";
          throw std::runtime_error("Verify the indicated residue pair.");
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
  std::cout << "threshold " << low << " last prime choices " << terminals.size()
            << " prefix cap " << bound << " displacement " << budget
            << " residue joins " << probes << " hits 0\n";
}
