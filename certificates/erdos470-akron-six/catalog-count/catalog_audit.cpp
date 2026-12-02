// Independent archive cardinality replay. Prime intervals are merged as each
// row arrives.
#include <algorithm>
#include <array>
#include <cassert>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <map>
#include <primecount.h>
#include <primesieve.h>
#include <string>
#include <unordered_map>
#include <vector>
using U = uint64_t;
using I = int64_t;
using E = std::array<unsigned, 6>;
using Basis = std::array<U, 5>;
using Intervals = std::map<E, std::map<U, U>>;
using Z = mpz_class;
struct PrimeRank {
  static constexpr U limit = 1000000000;
  size_t size = 0;
  uint32_t *primes;
  std::vector<unsigned> bins;
  PrimeRank() : bins(limit / 1024 + 2) {
    primes = static_cast<uint32_t *>(
        primesieve_generate_primes(2, limit, &size, UINT32_PRIMES));
    assert(primes && size == 50847534);
    size_t i = 0;
    for (size_t b = 0; b < bins.size(); ++b) {
      while (i < size && primes[i] < b * 1024)
        ++i;
      bins[b] = i;
    }
    assert(primes[0] == 2 && primes[size - 1] == 999999937);
  }
  ~PrimeRank() { primesieve_free(primes); }
  U pi(U x) const {
    assert(x <= limit);
    U b = x / 1024;
    return std::upper_bound(primes + bins[b], primes + bins[b + 1], x) - primes;
  }
  bool prime(U p) const {
    if (p <= limit)
      return p >= 2 && pi(p) > pi(p - 1);
    for (size_t j = 0; j < size; ++j) {
      U x = primes[j];
      if (x > p / x)
        return true;
      if (p % x == 0)
        return false;
    }
    throw std::runtime_error("Primality exceeds verified range.");
  }
};
struct Count {
  const PrimeRank &rank;
  I small = 0;
  std::unordered_map<U, I> high;
  void endpoint(U x, I w) {
    if (x <= PrimeRank::limit)
      small += I(rank.pi(x)) * w;
    else
      high[x] += w;
  }
  void span(U l, U h, I w = 1) {
    if (l > h)
      return;
    if (l == h) {
      if (rank.prime(l))
        small += w;
      return;
    }
    endpoint(h, w);
    endpoint(l - 1, -w);
  }
};
U number(const std::string &line, size_t &pos) {
  U out;
  auto a = line.data() + pos;
  auto z = std::from_chars(a, line.data() + line.size(), out);
  if (z.ec != std::errc())
    throw std::runtime_error("Unexpected numeric field.");
  pos = z.ptr - line.data();
  return out;
}
std::pair<Z, Z> prime_power(U p, unsigned e) {
  Z power;
  mpz_ui_pow_ui(power.get_mpz_t(), p, e);
  return {power, (power * p - 1) / (p - 1)};
}
U certify_primitive(const Basis &bases, const Intervals &rows,
                    const PrimeRank &rank) {
  U groups = 0;
  for (const auto &[e, spans] : rows) {
    Z m = 1, s = 1, largest = 1;
    for (size_t i = 0; i < bases.size(); ++i) {
      auto [v, t] = prime_power(bases[i], e[i]);
      m *= v;
      s *= t;
      if (t > largest)
        largest = t;
    }
    auto correct = [&](U lo, U hi) {
      auto [v, t] = prime_power(lo, e.back());
      auto [w, u] = prime_power(hi, e.back());
      Z sigma = s * t, excess = sigma - 2 * m * v;
      return s * u > 2 * m * w && excess * std::max(largest, t) < sigma;
    };
    U lo = spans.begin()->first, hi = spans.rbegin()->second;
    if (!correct(lo, hi)) {
      if (!(lo & 1))
        ++lo;
      if (!(hi & 1))
        --hi;
      while (lo <= hi && !rank.prime(lo))
        lo += 2;
      while (lo <= hi && !rank.prime(hi))
        hi -= 2;
      if (lo <= hi && !correct(lo, hi))
        throw std::runtime_error("Primitivity inequality failed.");
    }
    ++groups;
  }
  return groups;
}
int main(int argc, char **argv) {
  if (argc < 3 || argc > 4) {
    std::cerr << "Usage: catalog_audit RECORDS TERMS [PI_CACHE]\n";
    return 2;
  }
  std::ifstream data(argv[1]);
  std::ofstream terms(argv[2]);
  assert(data && terms);
  primesieve_set_num_threads(1);
  primecount_set_num_threads(1);
  assert(primecount_pi(1000000000) == 50847534);
  std::ifstream cache;
  if (argc == 4) {
    cache.open(argv[3]);
    assert(cache);
  }
  PrimeRank rank;
  Count count{rank}, duplicates{rank};
  std::unordered_map<U, U> pi;
  U x, v;
  while (cache >> x >> v) {
    if (pi.count(x))
      assert(pi.at(x) == v);
    pi[x] = v;
  }
  std::string line, old_prefix;
  Basis bases{};
  Intervals intervals;
  U groups = 0;
  uint64_t rows = 0, nheaders = 0, header_rows = 0, p0 = 0, lo = 0, hi = 0,
           clipped = 0;
  bool six = false;
  auto finish_header = [&]() {
    if (six) {
      assert(header_rows > 0 && lo > 0 && hi >= lo);
      if (lo <= p0)
        clipped += header_rows;
      count.span(std::max(lo, p0 + 1), hi, header_rows);
    }
  };
  while (std::getline(data, line)) {
    if (line.empty())
      continue;
    if (line[0] >= '0' && line[0] <= '9') {
      finish_header();
      header_rows = 0;
      size_t last = line.rfind(' ');
      assert(last != std::string::npos);
      six = line.find("^e5", last) != std::string::npos;
      if (!six)
        continue;
      ++nheaders;
      if (old_prefix.size() != last || line.compare(0, last, old_prefix) != 0) {
        groups += certify_primitive(bases, intervals, rank);
        intervals.clear();
        old_prefix = line.substr(0, last);
        Basis next{};
        size_t pos = 0;
        for (size_t i = 0; i < 5; ++i) {
          next[i] = number(old_prefix, pos);
          assert(rank.prime(next[i]) && (i == 0 || next[i] > next[i - 1]));
          assert(old_prefix.compare(pos, 3, "^e" + std::to_string(i)) == 0);
          pos += 3;
          if (i < 4) {
            assert(old_prefix[pos] == ' ');
            ++pos;
          }
        }
        assert(pos == old_prefix.size() && bases < next);
        bases = next;
        p0 = bases.back();
      }
      if (line[last + 1] == 'q') {
        lo = hi = 0;
      } else {
        size_t k = last + 1;
        lo = hi = number(line, k);
        assert(lo > p0 && rank.prime(lo));
      }
    } else if (six && line[0] == 'q') {
      size_t pos = 3;
      lo = number(line, pos);
      pos = line.find("->", pos) + 3;
      hi = number(line, pos);
    } else if (six && line[0] == ' ') {
      ++rows;
      ++header_rows;
      const U first = std::max(lo, p0 + 1);
      if (first > hi)
        continue;
      E e;
      size_t pos = 6;
      for (auto &a : e) {
        a = number(line, pos);
        pos += 2;
      }
      auto &spans = intervals[e];
      auto it = spans.lower_bound(first);
      if (it != spans.begin()) {
        auto prev = std::prev(it);
        if (prev->second + 1 >= first)
          it = prev;
      }
      U a = first, b = hi;
      while (it != spans.end() && it->first <= b + 1) {
        U il = std::max(first, it->first), ih = std::min(hi, it->second);
        if (il <= ih)
          duplicates.span(il, ih);
        a = std::min(a, it->first);
        b = std::max(b, it->second);
        it = spans.erase(it);
      }
      spans.emplace_hint(it, a, b);
    }
  }
  finish_header();
  groups += certify_primitive(bases, intervals, rank);
  if (rows != 228968379 || nheaders != 52778354)
    throw std::runtime_error("Unexpected source row count.");
  std::cout << "primitive fixed-prefix/exponent groups " << groups << '\n';
  std::cout << "six-prime headers " << nheaders << " exponent rows " << rows
            << " clipped exponent rows " << clipped << '\n';
  auto resolve = [&](const Count &c, unsigned tag) {
    I value = c.small;
    std::map<U, I> sorted(c.high.begin(), c.high.end());
    size_t terms_count = 0;
    for (auto [x, w] : sorted)
      if (w) {
        ++terms_count;
        terms << x << ' ' << tag << ' ' << w << '\n';
        if (!pi.count(x)) {
          if (x > U(std::numeric_limits<I>::max()))
            throw std::overflow_error("Prime-count argument is too large.");
          I exact = primecount_pi(I(x));
          if (exact <= 0)
            throw std::runtime_error("primecount failed.");
          pi[x] = exact;
        }
        value += I(pi.at(x)) * w;
      }
    std::cout << "tag " << tag << " small contribution " << c.small
              << " large terms " << terms_count << " total " << value << '\n';
    return value;
  };
  auto raw = resolve(count, 6), overlap = resolve(duplicates, 0);
  std::cout << "distinct integers " << raw - overlap << std::endl;
}
