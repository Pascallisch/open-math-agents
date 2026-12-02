// Accumulate exact pi(upper)-pi(lower-1) per printed exponent row, with the
// thesis's ordering rule.
#include <algorithm>
#include <array>
#include <cassert>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using I = int64_t;
using W = __uint128_t;
struct Table {
  U max;
  vector<U> bits;
  vector<uint32_t> pref;
  Table(U x) : max(x), bits(x / 128 + 1, ~U(0)), pref(bits.size()) {
    bits[0] &= ~U(1);
    for (U p = 3; p <= x / p; p += 2) {
      U i = p / 2;
      if (!(bits[i / 64] >> (i % 64) & 1))
        continue;
      for (U j = p * p / 2; j <= x / 2; j += p)
        bits[j / 64] &= ~(U(1) << (j % 64));
    }
    uint32_t sum = 0;
    for (size_t i = 0; i < bits.size(); ++i) {
      pref[i] = sum;
      sum += __builtin_popcountll(bits[i]);
    }
  }
  U pi(U x) {
    assert(x <= max);
    if (x < 2)
      return 0;
    U i = (x - 1) / 2;
    return 1 + pref[i / 64] +
           __builtin_popcountll(bits[i / 64] & (~U(0) >> (63 - i % 64)));
  }
};
U mpow(U a, U e, U m) {
  U z = 1;
  for (; e; e >>= 1) {
    if (e & 1)
      z = W(z) * a % m;
    a = W(a) * a % m;
  }
  return z;
}
bool isprime(U n) {
  if (n < 2)
    return false;
  for (U p : {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37})
    if (n % p == 0)
      return n == p;
  U d = n - 1;
  unsigned s = __builtin_ctzll(d);
  d >>= s;
  for (U a : {2u, 325u, 9375u, 28178u, 450775u, 9780504u, 1795265022u}) {
    if (a % n == 0)
      continue;
    U r = mpow(a % n, d, n);
    if (r == 1 || r == n - 1)
      continue;
    unsigned j = 1;
    for (; j < s; ++j) {
      r = W(r) * r % n;
      if (r == n - 1)
        break;
    }
    if (j == s)
      return false;
  }
  return true;
}
int main(int argc, char **argv) {
  if (argc < 4)
    return 1;
  ifstream f(argv[1]);
  ofstream terms(argv[2]);
  U length = stoull(argv[3]);
  Table sieve(argc > 4 ? stoull(argv[4]) : 1000000000);
  string line;
  array<I, 20> total{};
  array<U, 7> rows{}, copies{};
  map<pair<U, unsigned>, I> coeff;
  U pos = 0, p0 = 0, lo = 0, hi = 0, r = 0, peak = 0, bad = 0;
  unsigned k = 0, prev_k = 0, held_k = 0;
  vector<U> held_basis;
  map<U, vector<pair<U, U>>> union_rows;
  vector<U> basis, pre_basis, seen_rows;
  U prev_hi = 0, overlap = 0, unsorted = 0, duplicate = 0, invalidbase = 0;
  auto endpoint = [&](U n, I w) {
    if (n <= sieve.max)
      total[k] += w * static_cast<I>(sieve.pi(n));
    else
      coeff[{n, k}] += w;
  };
  auto finish = [&]() {
    if (!k || !r)
      return;
    rows[k] += r;
    if (lo <= p0)
      lo = p0 + 1;
    if (lo > hi)
      return;
    if (k == prev_k && basis == pre_basis) {
      if (lo <= prev_hi)
        ++overlap;
      prev_hi = max(prev_hi, hi);
    } else {
      if (prev_k > k || (prev_k == k && !(pre_basis < basis)))
        ++unsorted;
      for (U p : basis) {
        if (p <= sieve.max) {
          if (sieve.pi(p) == sieve.pi(p - 1))
            ++invalidbase;
        } else if (!isprime(p))
          ++invalidbase;
      }
      if (!is_sorted(basis.begin(), basis.end()) ||
          adjacent_find(basis.begin(), basis.end()) != basis.end())
        ++invalidbase;
      pre_basis = basis;
      prev_k = k;
      prev_hi = hi;
    }
    peak = max(peak, hi);
    if (lo == hi) {
      bool p = hi <= sieve.max ? sieve.pi(hi) != sieve.pi(hi - 1) : isprime(hi);
      if (!p)
        ++bad;
      else
        total[k] += r;
      ++copies[k];
      return;
    }
    endpoint(hi, r);
    endpoint(lo - 1, -static_cast<I>(r));
  };
  auto unique_add = [&](unsigned dim, U a, U b) {
    if (a > b)
      return;
    unsigned tag = dim + 10;
    if (a == b) {
      bool ok = a <= sieve.max ? sieve.pi(a) != sieve.pi(a - 1) : isprime(a);
      if (ok)
        ++total[tag];
      return;
    }
    if (b <= sieve.max)
      total[tag] += sieve.pi(b);
    else
      ++coeff[{b, tag}];
    if (a - 1 <= sieve.max)
      total[tag] -= sieve.pi(a - 1);
    else
      --coeff[{a - 1, tag}];
  };
  auto flush_union = [&]() {
    for (auto &[key, v] : union_rows) {
      sort(v.begin(), v.end());
      U a = 0, b = 0;
      for (auto [lo, hi] : v) {
        if (!a) {
          a = lo;
          b = hi;
        } else if (lo <= b + 1)
          b = max(b, hi);
        else {
          unique_add(held_k, a, b);
          a = lo;
          b = hi;
        }
      }
      if (a)
        unique_add(held_k, a, b);
    }
    union_rows.clear();
  };
  auto number = [&](size_t i) {
    U n;
    auto z = from_chars(line.data() + i, line.data() + line.size(), n);
    if (z.ec != errc{}) {
      cerr << "numeric endpoint overflow or corrupt text: " << line << endl;
      abort();
    }
    return n;
  };
  while (getline(f, line)) {
    if (!line.empty() && isdigit(line[0])) {
      finish();
      if (pos >= length) {
        r = 0;
        break;
      }
      r = 0;
      seen_rows.clear();
      basis.clear();
      auto last = line.rfind(' ');
      for (size_t h = 0; h < last;) {
        basis.push_back(number(h));
        auto n = line.find(' ', h);
        assert(n != string::npos);
        h = n + 1;
      }
      k = line[last + 1] == 'q' ? line[last + 4] - '0' + 1
                                : line[line.rfind('e') + 1] - '0' + 1;
      assert(3 <= k && k <= 6);
      auto prev = line.rfind(' ', last - 1);
      p0 = number(prev == string::npos ? 0 : prev + 1);
      if (held_k != k || basis != held_basis) {
        flush_union();
        held_k = k;
        held_basis = basis;
      }
      if (line[last + 1] == 'q') {
        lo = hi = 0;
      } else {
        lo = hi = number(last + 1);
      }
    } else if (!line.empty() && line[0] == 'q') {
      lo = number(3);
      hi = number(line.find(" -> ") + 4);
    } else if (!line.empty() && line[0] == ' ') {
      ++r;
      U key = 0;
      size_t col = 6;
      for (unsigned i = 0; i < k; ++i) {
        U v;
        auto rr = from_chars(line.data() + col, line.data() + line.size(), v);
        assert(rr.ec == errc() && v > 0 && v < 1024);
        col = rr.ptr - line.data() + 2;
        key = (key << 10) + v;
      }
      if (find(seen_rows.begin(), seen_rows.end(), key) != seen_rows.end())
        ++duplicate;
      seen_rows.push_back(key);
      U start = max(lo, p0 + 1);
      if (start <= hi)
        union_rows[key].emplace_back(start, hi);
    }
    pos += line.size() + 1;
  }
  finish();
  flush_union();
  for (auto [key, w] : coeff)
    if (w)
      terms << key.first << " " << key.second << " " << w << "\n";
  for (unsigned j = 3; j <= 6; ++j)
    cout << "k " << j << " rows " << rows[j] << " low contribution " << total[j]
         << " fixed headers " << copies[j] << endl;
  for (unsigned j = 3; j <= 6; ++j)
    cout << "k " << (j + 10) << " rows " << rows[j] << " low contribution "
         << total[j + 10] << " unique union of same exponent vectors" << endl;
  cout << "maximum endpoint " << peak << " nonprime explicit headers " << bad
       << " large terms before cancellation " << coeff.size()
       << " unordered prefix runs " << unsorted << " overlapping headers "
       << overlap << " repeated exponent rows " << duplicate
       << " nonprime or unsorted basis " << invalidbase << endl;
}
