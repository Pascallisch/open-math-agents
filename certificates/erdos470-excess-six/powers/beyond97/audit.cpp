// Choose the special residue class first, then the power of three before the
// final pair.
#define ERDOS470_LIBRARY
#include "../large-bases/by_exponent.cpp"

struct Engine {
  std::vector<U> regular, special{1};
  Search terminal{0, 0};
  U selected = 0;
  const U earlier;
  Engine(U cap, U previous) : earlier(previous) {
    for (U p : primes(cap))
      if (p >= 7) {
        if (p % 3 == 1)
          regular.push_back(p);
        else if (p % 9 != 8)
          special.push_back(p);
      }
  }
  void core(const std::vector<U> &asc, const Z &m, const Z &s, U exceptional) {
    U k = asc.size() + 3;
    if (asc.empty() || asc.back() <= earlier || k < 10)
      return;
    if (k == 10 &&
        !(asc[0] == 7 && ((asc[1] == 11 && (asc[2] == 19 || asc[2] == 31)) ||
                          (asc[1] == 19 && asc[2] == 29 && asc[3] == 31))))
      return;
    if (exceptional != 1 && exceptional % 9 != (k % 2 ? 5UL : 2UL))
      return;
    if (13 * s >= 18 * m)
      return;
    Z n = 3 * s, d = 2 * m;
    if (n > 2 * d) {
      Z x = (s - 1) / (3 * s - 4 * m), pw = 9;
      while (pw <= x / 3)
        pw *= 3;
      n = (3 * pw - 1) * s;
      d = 2 * pw * m;
    }
    assert(n < 2 * d);
    if (n * 224 * 224 * 224 <= 2 * d * 223 * 223 * 223)
      return;
    ++selected;
    Z bound = 4 * n / (2 * d - n);
    assert(bound.fits_ulong_p());
    for (U r : primes(bound.get_ui())) {
      if (r < 223 || n * (r + 1) * (r + 1) * (r + 1) <= 2 * d * r * r * r)
        continue;
      if (earlier >= 113 && exceptional == 1 && r % 3 == 2 &&
          r % 9 != (k % 2 ? 5UL : 2UL))
        continue;
      Z v = s * (r + 1);
      if (v % 9 != 0)
        terminal.subsets(m * r, v, r, 0);
    }
  }
  void run() {
    for (U special_prime : special) {
      for (U mask = 0; mask < (1UL << regular.size()); ++mask) {
        Z m = 1, s = 1;
        std::vector<U> asc;
        if (special_prime != 1) {
          asc.push_back(special_prime);
          m = special_prime;
          s = special_prime + 1;
        }
        for (U j = 0; j < regular.size(); ++j)
          if (mask & (1UL << j)) {
            U p = regular[j];
            m *= p;
            s *= p + 1;
            asc.push_back(p);
          }
        if (gcd_z(m, s) != 1)
          continue;
        std::sort(asc.begin(), asc.end());
        core(asc, m, s, special_prime);
      }
    }
    U bound = 0;
    for (auto &r : terminal.rows)
      bound = std::max(bound, r.pcap);
    std::cout << "coarse cores " << selected << " coarse extended prefixes "
              << terminal.rows.size() << " penultimate cap " << bound << "\n"
              << std::flush;
    terminal.table = primes(bound);
    for (const auto &row : terminal.rows)
      terminal.check(row);
    std::cout << "exponent contexts " << terminal.exponent_count
              << " exact prime trials " << terminal.prime_trials << " integral "
              << terminal.integral << "\n";
  }
};
int main(int argc, char **argv) {
#ifdef NDEBUG
  return 2;
#endif
  if (argc != 2 && argc != 3)
    return 2;
  U cap = std::stoul(argv[1]);
  U previous = argc == 3 ? std::stoul(argv[2]) : 97;
  if (cap < 101 || cap > 211 || previous < 97 || cap <= previous)
    return 2;
  Engine{cap, previous}.run();
}
