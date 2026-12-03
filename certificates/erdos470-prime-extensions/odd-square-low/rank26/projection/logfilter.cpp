// Outward-rounded log intervals retain every possible even exponent, including
// arbitrarily large values.
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using I = std::int64_t;
using U = std::uint64_t;
using Wide = __uint128_t;
constexpr U SCALE = U(1) << 60;
struct Bounds {
  I lo, hi;
};
struct Event {
  I lo, hi, next;
  std::uint32_t bit;
};

static Bounds logunit(U t) {
  if (t < 2)
    throw std::logic_error("nonpositive logarithm argument");
  if (t > SCALE)
    return {0, 1};
  U power = t;
  unsigned j = 1;
  I lo = 0, hi = 0;
  for (;;) {
    Wide d = Wide(power) * j;
    lo += I(SCALE / d);
    hi += I((SCALE + d - 1) / d);
    if (power > SCALE / t)
      break;
    power *= t;
    ++j;
  }
  return {lo, hi + 2};
}

static U limited(U n, U p) { return n > SCALE / p ? SCALE + 1 : n * p; }

struct Levels {
  std::array<Bounds, 25> v{};
  unsigned size = 0;
};
static Levels options(int p, int first) {
  U t = 1;
  for (int i = 0; i <= first; ++i)
    t = limited(t, p);
  Levels result;
  while (true) {
    if (result.size == result.v.size())
      throw std::logic_error("too many powers");
    result.v[result.size++] = logunit(t);
    if (t > SCALE)
      break;
    t = limited(limited(t, p), p);
  }
  return result;
}

class Filter {
  std::vector<int> minimum;
  std::vector<Levels> small;
  std::vector<Event> events;
  const Bounds seed = logunit(8);
  I total = 0, baseline_lo = 0, baseline_hi = 0;
  static bool more(const Event &a, const Event &b) { return a.hi > b.hi; }
  bool match(std::size_t pos, std::uint32_t used, I L, I H, I remaining) const {
    if (H < 0 || L > remaining)
      return false;
    if (L <= 0)
      return true;
    while (pos < events.size() && (used & events[pos].bit))
      ++pos;
    if (pos == events.size() || events[pos].hi <= 16)
      return true;
    const Event &e = events[pos];
    // Fix this level or pass to the next smaller deficit for this prime.
    return match(pos + 1, used | e.bit, L - e.hi, H - e.lo, remaining - e.hi) ||
           match(pos + 1, used, L, H, remaining - e.hi + e.next);
  }
  void add(int p, unsigned i) {
    const Levels &opts = small.at(p);
    total += opts.v[0].hi;
    for (unsigned j = 0; j + 1 < opts.size; ++j) {
      Bounds v = opts.v[j];
      events.push_back({v.lo, v.hi, opts.v[j + 1].hi, 1u << i});
    }
  }

public:
  Filter(const std::string &source) {
    minimum.assign(2001, 2);
    minimum[3] = 4;
    minimum[7] = 10;
    std::ifstream file(source);
    if (!file)
      throw std::runtime_error("missing minima");
    int p, e;
    while (file >> p >> e)
      minimum.at(p) = e;
    small.resize(2001);
    for (int v = 3; v <= 2000; v += 2)
      small[v] = options(v, minimum[v]);
  }
  void prepare(const std::array<int, 25> &prefix) {
    events.clear();
    total = 0;
    baseline_lo = -seed.hi - 1;
    baseline_hi = -seed.lo;
    add(3, 0);
    add(7, 1);
    for (unsigned i = 0; i < prefix.size(); ++i) {
      int p = prefix[i];
      Bounds log = logunit(p);
      baseline_lo += log.lo;
      baseline_hi += log.hi;
      add(p, i + 2);
    }
    std::stable_sort(events.begin(), events.end(), more);
  }
  bool pass(int p) const {
    Bounds log = logunit(p);
    I L = baseline_lo + log.lo, H = baseline_hi + log.hi;
    Levels opt = p <= 2000 ? small[p] : options(p, 2);
    for (unsigned i = 0; i < opt.size; ++i) {
      auto v = opt.v[i];
      if (match(0, 0, L - v.hi, H - v.lo, total))
        return true;
    }
    return false;
  }
};

int main(int argc, char **argv) {
  if (argc != 4 && argc != 5)
    return 2;
  std::uint64_t maximum = argc == 5 ? std::stoull(argv[4]) : UINT64_MAX;
  std::ifstream input(argv[2]);
  std::ofstream out(argv[3]);
  if (!input || !out)
    return 2;
  Filter filter(argv[1]);
  std::string line, previous;
  std::uint64_t count = 0, kept = 0, groups = 0;
  std::array<std::array<std::uint64_t, 2>, 20> by{};
  unsigned category = 0;
  while (count < maximum && std::getline(input, line)) {
    auto cut = line.rfind(' ');
    if (cut == std::string::npos)
      throw std::runtime_error("malformed support");
    if (previous.size() != cut || line.compare(0, cut, previous) != 0) {
      previous = line.substr(0, cut);
      std::istringstream f(previous);
      char type;
      unsigned idx;
      f >> type >> idx;
      if ((type != 'H' && type != 'L') || idx > 9)
        throw std::runtime_error("invalid class");
      category = idx + (type == 'H' ? 10 : 0);
      std::array<int, 25> prefix{};
      for (int &q : prefix)
        if (!(f >> q))
          throw std::runtime_error("missing prime");
      filter.prepare(prefix);
      ++groups;
    }
    int q;
    auto parsed =
        std::from_chars(line.data() + cut + 1, line.data() + line.size(), q);
    if (parsed.ec != std::errc() || parsed.ptr != line.data() + line.size())
      throw std::runtime_error("invalid last prime");
    ++by[category][0];
    ++count;
    if (filter.pass(q)) {
      out << line << "\n";
      ++kept;
      ++by[category][1];
    }
    if (count % 1000000 == 0)
      std::cout << "through " << count << " retained " << kept << "\n"
                << std::flush;
  }
  out.close();
  if (!out)
    throw std::runtime_error("output failure");
  std::cout << "processed " << count << " retained " << kept << " prefixes "
            << groups << "\n";
  for (unsigned i = 0; i < by.size(); ++i)
    if (by[i][0])
      std::cout << i << " " << by[i][0] << " " << by[i][1] << "\n";
}
