// Prove abundance and the deficiency of every maximal proper divisor by
// endpoint inequalities.
#define ERDOS470_PROFILE_NO_MAIN
#include "../../erdos470-coprime-to-six/profile_all.cpp"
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
  pair<Z, Z> blockz(const Z &q, unsigned e) {
    Z v;
    mpz_pow_ui(v.get_mpz_t(), q.get_mpz_t(), e);
    return {v, (v * q - 1) / (q - 1)};
  }
  struct Elementary {
    Z value = 1, sum = 1, largest_sum = 1;
  };
  map<Key, Elementary> base_data;
  Elementary elementary(const EVec &e, size_t length) {
    if (!length)
      return {};
    Key key{};
    if (length <= 4) {
      for (size_t i = 0; i < length; i++) {
        key[2 * i] = base[i];
        key[2 * i + 1] = e[i];
      }
      auto it = base_data.find(key);
      if (it != base_data.end())
        return it->second;
    }
    auto r = elementary(e, length - 1);
    auto [v, t] = val(base[length - 1], e[length - 1]);
    r.value *= v;
    r.sum *= t;
    if (t > r.largest_sum)
      r.largest_sum = t;
    if (length <= 4) {
      if (base_data.size() > 200000)
        base_data.clear();
      base_data.emplace(key, r);
    }
    return r;
  }
  void finish() {
    for (const auto &[e, w] : pending) {
      auto d = elementary(e, dim - 1);
      unsigned b = e[dim - 1];
      auto test = [&](const Z &low, const Z &high) {
        auto [l, t] = blockz(low, b);
        auto [h, u] = blockz(high, b);
        Z excess_low = d.sum * t - 2 * d.value * l,
          excess_high = d.sum * u - 2 * d.value * h;
        Z max_sum = max(t, d.largest_sum);
        return excess_high > 0 && excess_low * max_sum < d.sum * t;
      };
      ++groups[dim];
      ++range_nodes;
      if (test(w.lo, w.hi)) {
        closed[dim] += w.rows;
        continue;
      }
      assert(w.lo.fits_ulong_p() && w.hi.fits_ulong_p());
      U low = w.lo.get_ui(), high = w.hi.get_ui();
      while (low <= high && !prime(low))
        low += 2;
      while (low <= high && !prime(high))
        high -= 2;
      if (low > high || test(Z(low), Z(high))) {
        closed[dim] += w.rows;
        ++fallback[dim];
        continue;
      }
      ++fault[dim];
      rejects << "prefix";
      for (U p : base)
        rejects << " " << p;
      rejects << " exponents";
      for (size_t i = 0; i < dim; i++)
        rejects << " " << e[i];
      rejects << " range " << low << " " << high << " source rows " << w.rows
              << endl;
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
