// Integer outer bounds select supports which can still attain the excess at
// some power of three.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Big = mpz_class;
using U = std::uint64_t;
using Wide = __uint128_t;
constexpr int RANK = 26, PENULT = 1141, CAP = 12461463;
constexpr U Q = U(1) << 55;

struct Interval {
  U lo, hi;
};

Interval combine(Interval v, Interval w) {
  return {U((Wide(v.lo) * w.lo) / Q), U((Wide(v.hi) * w.hi + Q - 1) / Q)};
}

Interval prime_index(U p, unsigned min_exponent) {
  // Saturate at p/(p-1) and subtract at most 1/((p-1)p^e) for the lower bound.
  Wide sat = Wide(Q) * p;
  U lo = U(sat / (p - 1));
  Wide denominator = p - 1;
  for (unsigned i = 0; i < min_exponent && denominator < Q; ++i)
    denominator *= p;
  U change = U((Q + denominator - 1) / denominator);
  return {lo - change, U((sat + p - 2) / (p - 1))};
}

struct Projection {
  std::vector<int> small, all, mode;
  std::vector<Interval> indices;
  std::vector<std::array<Big, RANK + 1>> A, B;
  std::array<int, RANK> chosen{};
  std::array<U, 19> trits{};
  std::array<std::uint64_t, 10> below{}, passing{}, above{}, above_pass{};
  std::array<std::uint64_t, 2> prefixes{};
  std::ofstream file;
  int crossing_cap;
  static bool possibleSeed(Interval index, const std::array<U, 19> &powers) {
    if (index.hi <= 2 * Q)
      return false;
    U trigger = index.hi / (index.hi - 2 * Q);
    auto at = std::upper_bound(powers.begin(), powers.end(), trigger);
    if (at == powers.end())
      throw std::logic_error("insufficient seed powers");
    U t = *at;
    return Wide(index.lo) * (t - 1) <= Wide(2 * Q + 1) * t;
  }
  Projection(const std::string &minima, const std::string &out, int cc)
      : file(out), crossing_cap(cc) {
    if (!file)
      throw std::runtime_error("cannot open output");
    const int lim = std::max(CAP, cc);
    std::vector<bool> flag(lim + 1, true);
    flag[0] = flag[1] = false;
    for (int p = 2; p <= lim / p; ++p)
      if (flag[p])
        for (int z = p * p; z <= lim; z += p)
          flag[z] = false;
    for (int p = 109; p <= lim; ++p)
      if (flag[p] && (p == 109 || p > 135))
        all.push_back(p);
    std::ifstream in(minima);
    if (!in)
      throw std::runtime_error("missing exponent minima");
    mode.assign(2001, 2);
    int p, ex;
    while (in >> p >> ex) {
      if (p < 3 || p > 2000 || ex < 2 || ex % 2)
        throw std::runtime_error("bad minimum");
      mode[p] = ex;
    }
    for (int q : all) {
      indices.push_back(prime_index(q, q <= 2000 ? mode[q] : 2));
      if (q < 2000)
        small.push_back(q);
    }
    int end =
        std::upper_bound(small.begin(), small.end(), PENULT) - small.begin();
    A.resize(end);
    B.resize(end);
    for (int i = 0; i < end; ++i) {
      A[i][0] = B[i][0] = 1;
      for (int j = 1; j <= RANK; ++j) {
        A[i][j] = A[i][j - 1] * small.at(i + j - 1);
        B[i][j] = B[i][j - 1] * (small.at(i + j - 1) - 1);
      }
    }
    trits[0] = 243;
    for (std::size_t i = 1; i < trits.size(); ++i) {
      if (trits[i - 1] > UINT64_MAX / 9)
        trits[i] = UINT64_MAX;
      else
        trits[i] = trits[i - 1] * 9;
    }
    if (trits[trits.size() - 2] <= 3 * Q)
      throw std::logic_error("unsafe final sentinel");
  }
  void pass(int pos, int depth, const Big &n, const Big &d, Interval index,
            unsigned mask) {
    if (depth == RANK - 1) {
      int cap;
      bool high = n > d;
      if (high) {
        cap = crossing_cap;
        ++prefixes[1];
      } else {
        if (n == d)
          throw std::logic_error("parity");
        Big bound = (d - 1) / (d - n);
        if (bound > CAP)
          throw std::logic_error("exceeded published bound");
        cap = bound.get_si();
        ++prefixes[0];
      }
      auto last = std::upper_bound(all.begin() + pos, all.end(), cap);
      int missing = 0;
      while (missing < 9 && (mask & (1u << missing)))
        ++missing;
      auto &total = high ? above[missing] : below[missing];
      total += last - (all.begin() + pos);
      auto &kept = high ? above_pass[missing] : passing[missing];
      for (auto it = all.begin() + pos; it != last; ++it) {
        if (possibleSeed(combine(index, indices[it - all.begin()]), trits)) {
          ++kept;
          file << (high ? 'H' : 'L') << ' ' << missing;
          for (int j = 0; j < depth; ++j)
            file << ' ' << chosen[j];
          file << ' ' << *it << '\n';
        }
      }
      return;
    }
    int left = RANK - depth;
    for (int i = pos; i + left - 2 < int(A.size()); ++i) {
      if (n * A[i][left] <= d * B[i][left])
        break;
      int v = small[i];
      chosen[depth] = v;
      pass(i + 1, depth + 1, n * v, d * (v - 1), combine(index, indices[i]),
           i < 9 ? mask | (1u << i) : mask);
    }
  }
  void run() {
    Interval base = combine({3 * Q / 2, 3 * Q / 2}, prime_index(7, 10));
    pass(0, 0, Big(7), Big(8), base, 0);
    std::cout << "prefixes " << prefixes[0] << " " << prefixes[1] << "\n";
    for (int i = 0; i < 10; ++i)
      std::cout << i << " " << below[i] << " " << passing[i] << " " << above[i]
                << " " << above_pass[i] << "\n";
    file.close();
    if (!file)
      throw std::runtime_error("ledger write failed");
  }
};
int main(int argc, char **argv) {
  if (argc != 4)
    return 2;
  int cc = std::stoi(argv[3]);
  if (cc < 1141 || cc > CAP)
    return 2;
  Projection(argv[1], argv[2], cc).run();
}
