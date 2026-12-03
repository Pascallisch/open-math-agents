// Independent largest-prefix-prime-first audit. Bounds follow the odd atanh
// series.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <vector>

using Big = mpz_class;
using U = std::uint64_t;
using I = std::int64_t;
using W = __uint128_t;
constexpr U B = U(1) << 59;
constexpr int CAP = 12461463, CROSS = 100000;
struct Range {
  I low, high;
};
Range interval(U t) {
  if (t > B)
    return {0, 1};
  const U d = 2 * t - 1;
  const W square = W(d) * d;
  U v = d, odd = 1;
  I lo = 0, hi = 0;
  for (;;) {
    const W div = W(v) * odd;
    lo += I(2 * B / div);
    hi += I((2 * B + div - 1) / div);
    if (v > 2 * B / square)
      break;
    v *= U(square);
    odd += 2;
  }
  return {lo, hi + 2};
}
U mul(U a, U p) { return a > B / p ? B + 1 : a * p; }
using Chain = std::vector<Range>;
Chain chain(int p, int e) {
  U t = 1;
  for (int j = 0; j <= e; ++j)
    t = mul(t, p);
  Chain c;
  while (true) {
    auto z = interval(t);
    if (z.high <= 200) {
      c.push_back({0, z.high});
      return c;
    }
    c.push_back(z);
    t = mul(mul(t, p), p);
  }
}
struct Audit {
  std::vector<int> primes, minexp;
  std::vector<Range> logp;
  std::vector<Chain> levels;
  std::array<Big, 25> firstN, firstD;
  std::array<int, 25> chosen{};
  std::array<const Chain *, 26> groups{};
  std::array<I, 27> suffix{};
  const Range eight = interval(8);
  Chain three = chain(3, 4), seven = chain(7, 10);
  std::uint64_t count[2]{}, passed[2]{}, prefixes[2]{}, filtered = 0;
  std::ofstream out;
  Audit(const char *source, const char *dest) : out(dest) {
    if (!out)
      throw std::runtime_error("ledger");
    std::vector<bool> composite(CAP + 1);
    for (int n = 2; n <= CAP / n; ++n)
      if (!composite[n])
        for (int i = n * n; i <= CAP; i += n)
          composite[i] = true;
    for (int n = 109; n <= CAP; n += 2)
      if (!composite[n] && (n == 109 || n > 135))
        primes.push_back(n);
    minexp.assign(2001, 2);
    int p, e;
    std::ifstream f(source);
    if (!f)
      throw std::runtime_error("minima");
    while (f >> p >> e)
      minexp.at(p) = e;
    for (int v : primes) {
      logp.push_back(interval(v));
      levels.push_back(chain(v, v <= 2000 ? minexp[v] : 2));
    }
    firstN[0] = firstD[0] = 1;
    for (int k = 1; k <= 24; ++k) {
      firstN[k] = firstN[k - 1] * primes[k - 1];
      firstD[k] = firstD[k - 1] * (primes[k - 1] - 1);
    }
  }
  bool intersect(int i, I lo, I hi) const {
    if (hi < 0 || lo > suffix[i])
      return false;
    if (lo <= 0 || i == 26)
      return true;
    for (const auto z : *groups[i]) {
      if (z.low > hi)
        continue;
      if (z.high + suffix[i + 1] < lo)
        break;
      if (intersect(i + 1, lo - z.high, hi - z.low))
        return true;
    }
    return false;
  }
  void leaf(int last, const Big &n, const Big &d, Range logs, I loss) {
    int kind = n > d, cap = CROSS;
    ++prefixes[kind];
    if (!kind) {
      if (n == d)
        throw std::logic_error("equality");
      Big bound = (d - 1) / (d - n);
      if (bound > CAP)
        throw std::logic_error("cap");
      cap = int(bound.get_si());
    }
    const auto end =
        std::upper_bound(primes.begin() + last + 1, primes.end(), cap) -
        primes.begin();
    count[kind] += end - last - 1;
    bool loaded = false;
    for (auto j = last + 1; j < end; ++j) {
      const I lo = logs.low + logp[j].low - eight.high - 1,
              hi = logs.high + logp[j].high - eight.low;
      const auto &q = levels[j];
      auto at =
          std::lower_bound(three.begin(), three.end(), hi,
                           [](const Range &z, I cut) { return z.low > cut; });
      if (at == three.end() || at->high + loss + q.front().high < lo)
        continue;
      ++filtered;
      if (!loaded) {
        for (int i = 0; i < 25; ++i)
          groups[i] = &levels[chosen[i]];
        groups[25] = &seven;
        std::sort(groups.begin(), groups.end(), [](auto a, auto b) {
          return a->front().high > b->front().high;
        });
        for (int i = 25; i >= 0; --i)
          suffix[i] = suffix[i + 1] + groups[i]->front().high;
        if (suffix[0] != loss)
          throw std::logic_error("loss mismatch");
        loaded = true;
      }
      bool keep = false;
      for (;
           at != three.end() && at->high + loss + q.front().high >= lo && !keep;
           ++at)
        for (auto v : q) {
          if (v.low + at->low > hi)
            continue;
          if (v.high + at->high + loss < lo)
            break;
          if (intersect(0, lo - at->high - v.high, hi - at->low - v.low)) {
            keep = true;
            break;
          }
        }
      if (keep) {
        ++passed[kind];
        out << (kind ? 'H' : 'L') << " 0";
        for (int i : chosen)
          out << ' ' << primes[i];
        out << ' ' << primes[j] << '\n';
      }
    }
  }
  void descend(int left, int upper, int last, const Big &n, const Big &d,
               Range logs, I loss) {
    if (!left) {
      leaf(last, n, d, logs, loss);
      return;
    }
    const int least = primes[last + 1];
    Big a = n * least * firstN[left - 1],
        b = d * (least - 1) * firstD[left - 1];
    for (int i = left - 1; i < upper; ++i) {
      int p = primes[i];
      if (a * p <= b * (p - 1))
        break;
      chosen[left - 1] = i;
      descend(left - 1, i, last, n * p, d * (p - 1),
              {logs.low + logp[i].low, logs.high + logp[i].high},
              loss + levels[i].front().high);
    }
  }
  void run() {
    for (int j = 24; primes[j] <= 1141; ++j) {
      int p = primes[j];
      chosen[24] = j;
      descend(24, j, j, Big(7 * p), Big(8 * (p - 1)), logp[j],
              levels[j].front().high + seven.front().high);
    }
    out.close();
    if (!out)
      throw std::runtime_error("output");
    std::cout << "prefixes " << prefixes[0] << ' ' << prefixes[1]
              << " supports " << count[0] << ' ' << count[1] << " seed_filter "
              << filtered << " retained " << passed[0] << ' ' << passed[1]
              << '\n';
  }
};
int main(int argc, char **argv) {
  if (argc != 3)
    return 2;
  Audit(argv[1], argv[2]).run();
}
