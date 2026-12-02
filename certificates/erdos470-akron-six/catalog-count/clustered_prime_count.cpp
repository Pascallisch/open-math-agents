// Evaluate sum of weights times pi(x), batching nearby endpoints into sorted
// sieve intervals.
#include <algorithm>
#include <cassert>
#include <cerrno>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <primecount.h>
#include <primesieve.h>
#include <vector>
using U = uint64_t;
using I = int64_t;
struct Endpoint {
  U n;
  I weight;
};
int main(int argc, char **argv) {
  if (argc != 4)
    return 2;
  std::ifstream data(argv[1]), cache(argv[2]);
  std::ofstream ledger(argv[3]);
  std::vector<Endpoint> terms;
  std::map<U, U> known;
  U n, px;
  unsigned k;
  I weight;
  while (data >> n >> k >> weight)
    if (k == 6)
      terms.push_back({n, weight});
  while (cache >> n >> px)
    known.emplace(n, px);
  assert(std::is_sorted(terms.begin(), terms.end(),
                        [](auto a, auto b) { return a.n < b.n; }));
  primecount_set_num_threads(1);
  primesieve_set_num_threads(1);
  assert(primecount_pi(1000000000) == 50847534);
  size_t clusters = 0, anchors = 0, seen = 0;
  I total = 0;
  for (size_t i = 0; i < terms.size();) {
    const U first = terms[i].n;
    const U threshold =
        std::min<U>(6000000, std::max<U>(100000, U(std::sqrt(double(first)))));
    size_t j = i + 1;
    while (j < terms.size() && terms[j].n - terms[j - 1].n <= threshold &&
           terms[j].n - first <= 10000000)
      ++j;
    const U last = terms[j - 1].n;
    I w = 0;
    size_t anchor = i;
    for (size_t t = i; t < j; t++) {
      w += terms[t].weight;
      if (known.count(terms[t].n))
        anchor = t;
    }
    size_t size = 0;
    U *primes = nullptr;
    if (first < last) {
      errno = 0;
      primes = (U *)primesieve_generate_primes(first + 1, last, &size,
                                               UINT64_PRIMES);
      assert(errno != EDOM);
      assert(!size ||
             (primes && first < primes[0] && primes[size - 1] <= last));
    }
    auto relative = [&](U x) -> U {
      if (size == 0)
        return 0;
      return std::upper_bound(primes, primes + size, x) - primes;
    };
    I base = 0;
    if (w) {
      ++anchors;
      I val = known.count(terms[anchor].n) ? known.at(terms[anchor].n)
                                           : primecount_pi(terms[anchor].n);
      assert(val > 0);
      base = val - I(relative(terms[anchor].n));
    }
    I part = w * base;
    for (size_t t = i; t < j; t++) {
      U delta = relative(terms[t].n);
      part += terms[t].weight * I(delta);
      if (w && known.count(terms[t].n))
        assert(I(known.at(terms[t].n)) == base + I(delta));
    }
    if (primes)
      primesieve_free(primes);
    total += part;
    ++clusters;
    seen = j;
    ledger << first << ' ' << last << ' ' << j - i << ' ' << w << ' ' << part
           << '\n';
    if ((clusters % 5000) == 0)
      std::cerr << "clusters " << clusters << " through " << last
                << " endpoints " << seen << std::endl;
    i = j;
  }
  std::cout << "distinct endpoints " << seen << " clusters " << clusters
            << " anchors " << anchors << " large endpoint contribution "
            << total << std::endl;
}
