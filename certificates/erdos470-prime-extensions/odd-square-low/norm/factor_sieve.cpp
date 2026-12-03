// Factor p^2+p+1 for all prime p up to the given limit using its roots modulo
// r.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <vector>

using u64 = std::uint64_t;
constexpr std::array<int, 3> discriminant = {-10, -30, -46};

static u64 power(u64 a, u64 e, u64 m) {
  u64 result = 1;
  while (e) {
    if (e & 1)
      result = result * a % m;
    a = a * a % m;
    e /= 2;
  }
  return result;
}

static int compatibility(u64 r) {
  if (r == 7)
    return 0;
  int mask = 0;
  for (unsigned j = 0; j < discriminant.size(); ++j) {
    mpz_class d = discriminant[j], modulus = static_cast<unsigned long>(r);
    // r=3 is accounted for by the separate 3-adic budget.
    if (r == 3 || mpz_legendre(d.get_mpz_t(), modulus.get_mpz_t()) == 1)
      mask |= 1 << j;
  }
  return mask;
}

static std::vector<bool> primes(int limit) {
  std::vector<bool> result(limit + 1, true);
  result[0] = result[1] = false;
  for (int p = 2; p <= limit / p; ++p)
    if (result[p]) {
      for (int i = p * p; i <= limit; i += p)
        result[i] = false;
    }
  return result;
}

int main(int argc, char **argv) {
  if (argc != 2)
    return 2;
  int limit = std::stoi(argv[1]);
  if (limit < 100 || limit > 100000000)
    return 2;
  auto prime = primes(limit + 1);
  std::vector<u64> remainder(limit / 2 + 1);
  std::vector<unsigned char> mask(remainder.size(), 7);
  for (int p = 11; p <= limit; p += 2)
    if (prime[p]) {
      u64 value = u64(p) * p + p + 1;
      if (value % 3 == 0)
        value /= 3;
      if (value % 3 == 0)
        throw std::logic_error("unexpected factor 9");
      remainder[p / 2] = value;
    }
  for (int r = 7; r <= limit + 1; r += 6)
    if (prime[r]) {
      int root = 1;
      for (int g = 2; root == 1; ++g)
        root = int(power(g, (r - 1) / 3, r));
      if (root <= 1 || (u64(root) * root + root + 1) % r != 0)
        throw std::logic_error("root");
      int accept = compatibility(r);
      for (int residue : {root, r - 1 - root}) {
        int start = residue % 2 ? residue : residue + r;
        for (int p = start; p <= limit; p += 2 * r) {
          if (!remainder[p / 2])
            continue;
          auto &v = remainder[p / 2];
          if (v % r != 0)
            throw std::logic_error("missing factor");
          do {
            v /= r;
          } while (v % r == 0);
          mask[p / 2] &= accept;
        }
      }
    }
  for (int p = 11; p <= limit; p += 2)
    if (prime[p]) {
      u64 last = remainder[p / 2];
      if (last != 1) {
        if (last <= u64(limit + 1))
          throw std::logic_error("unfinished factor");
        mask[p / 2] &= compatibility(last);
      }
      if (mask[p / 2])
        std::cout << p << " " << int(mask[p / 2]) << "\n";
    }
}
