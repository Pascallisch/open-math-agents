// Count third primes by exact endpoints. No array of candidate triples is built.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <vector>

using I = std::int64_t;
using Wide = __int128_t;

std::vector<int> primes_to(int limit) {
    std::vector<bool> composite(limit / 2 + 1, false);
    for (I k = 3; k*k <= limit; k += 2) {
        if (!composite[k / 2])
            for (I j = k*k; j <= limit; j += 2*k) composite[j / 2] = true;
    }
    std::vector<int> primes{2};
    for (int i = 3; i <= limit; i += 2)
        if (!composite[i / 2]) primes.push_back(i);
    return primes;
}

struct Pair { I p, q, h1, s1, h2, s2, deficiency, last; };

int main() {
    constexpr I h = 1155, s = 2304, safe_q = 100000;
    const auto first = primes_to(safe_q);
    std::vector<Pair> pairs;
    I max_last = 0;
    for (int p : first) {
        if (p <= 11) continue;
        if (Wide(s)*(p+1)*(p+1)*(p+1) <= Wide(2*h)*p*p*p) break;
        I h1 = h*p, s1 = s*(p+1);
        if (s1 >= 2*h1) continue;
        assert(Wide(s1)*(safe_q+1)*(safe_q+1) <= Wide(2*h1)*safe_q*safe_q);
        for (auto qi = std::upper_bound(first.begin(), first.end(), p); qi != first.end(); ++qi) {
            I q = *qi;
            if (Wide(s1)*(q+1)*(q+1) <= Wide(2*h1)*q*q) break;
            I h2 = h1*q, s2 = s1*(q+1), d = 2*h2-s2;
            if (d <= 0) continue;
            I last = (s2-1)/d;
            if (last > q) {
                pairs.push_back({p,q,h1,s1,h2,s2,d,last});
                max_last = std::max(max_last,last);
            }
        }
    }
    assert(max_last < 300000000);
    auto primes = primes_to(static_cast<int>(max_last));
    auto count = [&](I a,I b)->I {
        if (a > b) return 0;
        return std::upper_bound(primes.begin(),primes.end(),b) -
               std::lower_bound(primes.begin(),primes.end(),a);
    };
    std::array<I,4> classes{};
    I gaps = 0, minimum = max_last;
    std::array<I,3> example{};
    for (auto [p,q,h1,s1,h2,s2,d,hi] : pairs) {
        I lo = q+1;
        if (!count(lo,hi)) continue;
        I r = *std::prev(std::upper_bound(primes.begin(),primes.end(),hi));
        assert(p <= 1144 && q <= s1-h1-5 && r <= s2-h2-5);
        I e = s2-d*r;
        assert(s2 % 12 == 0 && d % 12 == 6 && e % 12 == 6);
        if (e < minimum) { minimum=e; example={p,q,r}; }
        // E>=r, E>=q, E>=p in nested initial segments of the final-prime interval.
        I a = s2/(d+1), b = (s2-q)/d, c = (s2-p)/d;
        std::array<I,4> ends{std::min(hi,a),std::min(hi,b),std::min(hi,c),hi};
        I start = lo;
        for (int j=0;j<4;j++) {
            I end=ends[j];
            classes[j] += count(start,end);
            auto impossible = [&](I lower_e,I upper_e) {
                // The windows below always have positive lower endpoint.
                I lb = (s2-upper_e+d-1)/d;
                I ub = (s2-lower_e)/d;
                return count(std::max(start,lb),std::min(end,ub));
            };
            if (j==1) {
                gaps += impossible(s2-h2+1,h2-1);
                assert(s2-d*start<=s2);
            } else if (j==2) {
                gaps += impossible(s1-h1+1,h1-1) + impossible(s1+1,s2);
            } else if (j==3) {
                assert(p<2304);
            }
            start=std::max(start,end+1);
        }
    }
    I total=0;
    for (std::size_t j = 0; j < classes.size(); ++j) {
        if (j) std::cout << ' ';
        std::cout << classes[j];
        total += classes[j];
    }
    std::cout << "\ntotal " << total << " last integer " << max_last
              << " minimum excess " << minimum << " at " << example[0] << ' '
              << example[1] << ' ' << example[2] << " residual gaps " << gaps << '\n';
    assert(total==99847577 && max_last==271878143 && minimum==42 && gaps==0);
}
