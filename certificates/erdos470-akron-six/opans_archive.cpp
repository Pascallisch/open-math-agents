// Screen the published Akron OPAN archive's explicit factorizations and prime
// ranges.
#define ERDOS470_PROFILE_NO_MAIN
#include "../erdos470-coprime-to-six/profile_all.cpp"
#include <array>
#include <charconv>
#include <fstream>
#include <sstream>
using EVec = array<unsigned, 6>;
using Key = array<U, 8>;
struct Span {
  Z lo = 0, hi = 0;
  U rows = 0;
};
struct Prefix {
  Z n = 1, s = 1;
  Interval iv;
};
struct Audit {
  Search sets;
  static pair<Z, Z> val(U p, unsigned exponent) {
    Z v = power(p, exponent);
    return {v, (v * p - 1) / (p - 1)};
  }

  vector<U> smallprimes, base;
  vector<bool> composite;
  map<Key, Prefix> smallcache;
  map<EVec, Span> pending;
  Z lo = 0, hi = 0;
  bool active = false, range_unknown = false, with = false, hasrow = false;
  size_t dim = 0;
  array<U, 7> rows{}, headers{}, ranges{}, expanded{}, ordered{}, clipped{},
      empty{}, groups{}, closed{}, fallback{}, fault{};
  U offset = 0, range_nodes = 0;
  ofstream rejects;
  void sieve() {
    U n = 36550417;
    composite.assign(n + 1, false);
    composite[0] = composite[1] = true;
    for (U i = 2; i <= n; ++i)
      if (!composite[i]) {
        smallprimes.push_back(i);
        if (i <= n / i)
          for (U j = i * i; j <= n; j += i)
            composite[j] = true;
      }
  }
  bool prime(U n) const {
    if (n < composite.size())
      return !composite[n];
    for (U p : smallprimes) {
      if (p > n / p)
        return true;
      if (n % p == 0)
        return false;
    }
    for (U p = smallprimes.back() + 2; p <= n / p; p += 2)
      if (n % p == 0)
        return false;
    return true;
  }
  Prefix data(const EVec &e, size_t len) {
    if (!len)
      return {};
    Key key{};
    if (len <= 4) {
      for (size_t i = 0; i < len; ++i) {
        key[2 * i] = base[i];
        key[2 * i + 1] = e[i];
      }
      auto it = smallcache.find(key);
      if (it != smallcache.end())
        return it->second;
    }
    Prefix d = data(e, len - 1);
    auto [v, t] = val(base[len - 1], e[len - 1]);
    d.n *= v;
    d.s *= t;
    if (d.iv.margin &&
        base[len - 1] * d.iv.gap <= d.iv.total - 2 * d.iv.margin + 1)
      d.iv.total *= t;
    else {
      d.iv = {};
      if (len >= 3) {
        sets.blocks.clear();
        for (size_t i = 0; i < len; ++i)
          sets.blocks.emplace_back(base[i], e[i]);
        d.iv = sets.seed();
      }
    }
    if (len <= 4) {
      if (smallcache.size() > 200000)
        smallcache.clear();
      smallcache.emplace(key, d);
    }
    return d;
  }
  pair<Z, Z> blockz(const Z &q, unsigned e) {
    Z v;
    mpz_pow_ui(v.get_mpz_t(), q.get_mpz_t(), e);
    return {v, (v * q - 1) / (q - 1)};
  }
  bool explicit_subset(const EVec &e, const Z &q, const Z &target) {
    if (target < 0)
      return false;
    if (target == 0)
      return true;
    vector<Z> ds{1};
    for (size_t i = 0; i < dim; ++i) {
      Z p = i + 1 == dim ? q : Z(base[i]);
      size_t old = ds.size();
      Z factor = 1;
      for (unsigned j = 0; j < e[i]; ++j) {
        factor *= p;
        if (factor > target)
          break;
        for (size_t h = 0; h < old; ++h) {
          Z x = ds[h] * factor;
          if (x <= target)
            ds.push_back(x);
        }
      }
    }
    Z n = 1;
    for (size_t i = 0; i < dim; ++i) {
      Z p = i + 1 == dim ? q : Z(base[i]), v;
      mpz_pow_ui(v.get_mpz_t(), p.get_mpz_t(), e[i]);
      n *= v;
    }
    sort(ds.begin(), ds.end());
    if (ds.back() == n)
      ds.pop_back();
    for (U cap : {10000UL, 100000UL, 500000UL}) {
      Z bits = 1, rem = target;
      U total = 0;
      size_t j = 0;
      while (j < ds.size() && ds[j] <= cap - total) {
        U v = ds[j].get_ui();
        bits |= bits << v;
        total += v;
        ++j;
      }
      for (size_t i = ds.size(); i-- > j;) {
        if (rem <= total && mpz_tstbit(bits.get_mpz_t(), rem.get_ui()))
          break;
        if (ds[i] <= rem)
          rem -= ds[i];
      }
      if (rem <= total && mpz_tstbit(bits.get_mpz_t(), rem.get_ui()))
        return true;
    }
    return false;
  }
  bool full_profile(const EVec &e, Prefix &d) {
    sets.blocks.clear();
    for (size_t i = 0; i + 1 < dim; ++i)
      sets.blocks.emplace_back(base[i], e[i]);
    d.iv = sets.seed();
    return d.iv.margin;
  }
  bool verify(const EVec &e, const Prefix &d, const Z &l, const Z &h,
              bool refined = false) {
    ++range_nodes;
    if (l > h)
      return true;
    if (l == h && d.n % l == 0)
      return true; // q denotes a fresh prime in a k-distinct-prime family.
    unsigned exp = e[dim - 1];
    auto [vl, tl] = blockz(l, exp);
    auto [vh, th] = l == h ? pair<Z, Z>{vl, tl} : blockz(h, exp);
    Z el = d.s * tl - 2 * d.n * vl, eh = d.s * th - 2 * d.n * vh;
    auto [T, g, L] = d.iv;
    if (L && el >= L && eh >= L) {
      if (h * g <= T - 2 * L + 1)
        return true;
      Z deficit = 2 * d.n - d.s,
        emax = d.s * (th - vh) - (deficit >= 0 ? deficit * vl : deficit * vh);
      if (emax <= T - L || (h <= T - 2 * L + 1 && emax <= T + l - L))
        return true;
    }
    if (l == h) {
      if (mpz_probab_prime_p(l.get_mpz_t(), 20) == 0)
        return true;
      if (eh >= 0 && explicit_subset(e, l, eh)) {
        ++fallback[dim];
        return true;
      }
      return false;
    }
    if (!refined && dim > 3) {
      Prefix exact = d;
      if (full_profile(e, exact)) {
        return verify(e, exact, l, h, true);
      }
    }
    // A lower endpoint with negative formal excess may reflect an over-enlarged
    // group; inspect its original rows on retry.
    if (eh < 0)
      return false;
    Z mid = l * h;
    mpz_sqrt(mid.get_mpz_t(), mid.get_mpz_t());
    if (mid % 2 == 0)
      ++mid;
    if (mid >= h)
      mid = h - 2;
    if (mid < l)
      mid = l;
    return verify(e, d, l, mid, true) && verify(e, d, mid + 2, h, true);
  }
  void finish() {
    for (const auto &item : pending) {
      const auto &e = item.first;
      const auto &w = item.second;
      auto d = data(e, dim - 1);
      ++groups[dim];
      if (verify(e, d, w.lo, w.hi)) {
        closed[dim] += w.rows;
        continue;
      }
      ++fault[dim];
      rejects << "prefix";
      for (U p : base)
        rejects << " " << p;
      rejects << " e";
      for (size_t i = 0; i < dim; ++i)
        rejects << " " << e[i];
      rejects << " q " << w.lo << " " << w.hi << " rows " << w.rows
              << " near byte " << offset << endl;
    }
    pending.clear();
  }
  void malformed(const string &line) {
    cerr << "Unparsed or unexpected archive data near byte " << offset << ": "
         << line.substr(0, 240) << endl;
    abort();
  }
  void parse(const string &line) {
    if (line.empty() || line == "\r")
      return;
    if (line[0] >= '0' && line[0] <= '9') {
      if (active && !hasrow)
        malformed(line);
      vector<U> core;
      Z final = 0;
      bool qr = false;
      size_t j = 0;
      unsigned ind = 0;
      while (j < line.size() && line[j] != '\r') {
        while (j < line.size() && line[j] == ' ')
          ++j;
        if (j >= line.size() || line[j] == '\r')
          break;
        size_t begin = j;
        if (line[j] == 'q') {
          qr = true;
          ++j;
        } else {
          while (j < line.size() && isdigit(line[j]))
            ++j;
          if (j == begin)
            malformed(line);
        }
        size_t stop = j;
        if (j + 2 >= line.size() || line[j] != '^' || line[j + 1] != 'e' ||
            line[j + 2] != char('0' + ind))
          malformed(line);
        j += 3;
        bool last = j == line.size() || line[j] == '\r' ||
                    line.find_first_not_of(' ', j) == string::npos;
        if (!last) {
          if (qr)
            malformed(line);
          U p;
          auto res = from_chars(line.data() + begin, line.data() + stop, p);
          if (res.ec != errc{})
            malformed(line);
          core.push_back(p);
        } else if (!qr) {
          final.set_str(line.substr(begin, stop - begin), 10);
        }
        ++ind;
      }
      if (ind < 3 || ind > 6 || core.size() + 1 != ind)
        malformed(line);
      if (!active || core != base) {
        U previous = 2;
        for (U p : core) {
          if (p <= previous || !prime(p))
            malformed(line);
          previous = p;
        }
      }
      if (!qr && (!final.fits_ulong_p() || final <= core.back() ||
                  !prime(final.get_ui())))
        malformed(line);
      if (active && (core != base || ind != dim))
        finish();
      base = move(core);
      dim = ind;
      active = true;
      range_unknown = qr;
      with = false;
      hasrow = false;
      lo = hi = final;
      ++headers[dim];
      return;
    }
    if (!active)
      malformed(line);
    if (line.rfind("q: ", 0) == 0) {
      size_t j = line.find(" -> ");
      if (!range_unknown || j == string::npos)
        malformed(line);
      lo.set_str(line.substr(3, j - 3), 10);
      hi.set_str(line.substr(j + 4), 10);
      range_unknown = false;
      ++ranges[dim];
      return;
    }
    if (line.rfind("With {", 0) == 0) {
      if (range_unknown || with || lo == 0 || hi < lo || lo < 3)
        malformed(line);
      with = true;
      return;
    }
    if (line.rfind("     {", 0) != 0 || !with)
      malformed(line);
    EVec e{};
    size_t j = 6;
    for (size_t i = 0; i < dim; ++i) {
      auto z = from_chars(line.data() + j, line.data() + line.size(), e[i]);
      if (z.ec != errc{} || !e[i] || z.ptr + 2 > line.data() + line.size() ||
          z.ptr[0] != ',' || z.ptr[1] != ' ')
        malformed(line);
      j = z.ptr - line.data() + 2;
    }
    if (j >= line.size() || line[j] != '}')
      malformed(line);
    ++rows[dim];
    hasrow = true;
    Z first = lo;
    if (first <= base.back()) {
      ++clipped[dim];
      first = base.back() + 2;
    }
    if (mpz_even_p(first.get_mpz_t()))
      ++first;
    Z last = hi;
    if (mpz_even_p(last.get_mpz_t()))
      --last;
    if (first > last) {
      ++empty[dim];
      ++closed[dim];
    } else {
      auto &span = pending[e];
      if (!span.rows) {
        span.lo = first;
        span.hi = last;
      } else {
        if (first < span.lo)
          span.lo = first;
        if (last > span.hi)
          span.hi = last;
      }
      ++span.rows;
    }
    if (dim < 6) {
      if (!hi.fits_ulong_p() || hi > 36550417)
        malformed(line);
      auto a = lower_bound(smallprimes.begin(), smallprimes.end(), lo.get_ui()),
           b = upper_bound(a, smallprimes.end(), hi.get_ui());
      expanded[dim] += b - a;
      auto first_larger = upper_bound(a, b, base.back());
      ordered[dim] += b - first_larger;
    }
  }
  void execute(const string &file, U start, U stop,
               const string &pending_path) {
    sieve();
    rejects.open(pending_path);
    ifstream source;
    if (file != "-")
      source.open(file, ios::binary);
    istream &in = file == "-" ? cin : static_cast<istream &>(source);
    if (!in || !rejects || (file == "-" && start != 0))
      abort();
    string line;
    offset = start;
    if (start) {
      in.seekg(start - 1);
      char prev;
      in.get(prev);
      if (prev != '\n') {
        getline(in, line);
        offset += line.size() + 1;
      }
    }
    bool begun = false;
    U lines = 0;
    while (getline(in, line)) {
      bool header = !line.empty() && isdigit(line[0]);
      if (header && offset >= stop)
        break;
      if (header)
        begun = true;
      if (begun) {
        parse(line);
        ++lines;
      }
      offset += line.size() + 1;
    }
    if (active) {
      if (!hasrow)
        malformed("end of shard");
      finish();
    }
    cout << "shard " << start << " stop " << stop << " decoded through "
         << offset << " lines " << lines << " certificate nodes " << range_nodes
         << endl;
    for (unsigned k = 3; k <= 6; ++k)
      cout << "k " << k << " headers " << headers[k] << " interval headers "
           << ranges[k] << " exponent rows " << rows[k] << " pooled groups "
           << groups[k] << " certified rows " << closed[k]
           << " explicit subsets " << fallback[k] << " rejected groups "
           << fault[k] << " expanded through five " << expanded[k]
           << " ordered through five " << ordered[k] << " clipped rows "
           << clipped[k] << " empty rows " << empty[k] << endl;
  }
};
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  if (argc != 5) {
    cerr << "Usage: opans_archive FILE_OR_STDIN_DASH START STOP "
            "PENDING_OUTPUT\n";
    return 1;
  }
  Audit a;
  a.execute(argv[1], stoul(argv[2]), stoul(argv[3]), argv[4]);
}
